from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
import datetime
import hashlib

class BbvaImportWizard(models.TransientModel):
    _name = 'bbva.import.wizard'
    _description = 'Importador de Extractos BBVA'

    journal_id = fields.Many2one('account.journal', string='Diario Bancario', required=True, domain=[('type', '=', 'bank')])
    raw_text = fields.Text(string='Texto del Extracto', required=True)
    test_mode = fields.Boolean(string="Modo Pruebas (Ignorar Duplicados)", default=False)

    def action_process_import(self):
        self.ensure_one()
        if not self.raw_text:
            raise ValidationError(_("El texto del extracto no puede estar vacío."))

        lines = self.raw_text.splitlines()
        created_move_ids = []
        
        for i, line in enumerate(lines):
            line = line.strip('\n').strip('\r')
            if not line:
                continue
            
            # Solo procesar líneas de transacciones (empiezan con '2')
            if not line.startswith('2'):
                continue
            
            if len(line) < 160:
                raise ValidationError(_("Error en línea %s: Formato inválido (Longitud menor a 160 caracteres).") % (i + 1))

            try:
                # Slicing basado en ingeniería inversa AJEMEX
                bank_ref = line[11:26].strip()
                concept = line[26:90].strip()
                raw_amount = float(line[90:105])
                sign = line[121:122]
                raw_date = line[128:136] # DD/MM/YY
                
                # Mapeo de signos
                multiplier = -1 if sign in ['N', 'P'] else 1
                amount = raw_amount * multiplier
                
                # Formateo de fecha
                try:
                    move_date = datetime.datetime.strptime(raw_date, "%d/%m/%y").date()
                except:
                    # Fallback si el formato varía ligeramente
                    move_date = fields.Date.today()

                # Generar hash único para control de duplicados
                hash_str = f"{self.journal_id.id}_{raw_date}_{bank_ref}_{raw_amount}_{sign}"
                import_hash = hashlib.md5(hash_str.encode()).hexdigest()

                # Verificar duplicados
                if not self.test_mode:
                    existing = self.env['account.move'].search([('bbva_import_hash', '=', import_hash)], limit=1)
                    if existing:
                        continue

                # Preparar Asiento Contable (account.move)
                # En Community creamos un asiento de diario
                move_vals = {
                    'move_type': 'entry',
                    'journal_id': self.journal_id.id,
                    'date': move_date,
                    'ref': f"[{bank_ref}] {concept}",
                    'bbva_import_hash': import_hash,
                    'line_ids': self._prepare_move_lines(amount, self.journal_id, concept),
                }
                
                move = self.env['account.move'].create(move_vals)
                created_move_ids.append(move.id)

            except ValueError as e:
                raise ValidationError(_("Error al procesar valores numéricos en la línea %s: %s") % (i + 1, str(e)))
            except Exception as e:
                raise ValidationError(_("Error inesperado en la línea %s: %s") % (i + 1, str(e)))

        if not created_move_ids:
            return {
                'type': 'ir.actions.client',
                'tag': 'display_notification',
                'params': {
                    'title': _('Importación Finalizada'),
                    'message': _('No se importaron nuevas líneas (posibles duplicados).'),
                    'sticky': False,
                }
            }

        # Devolver vista de los movimientos creados
        return {
            'name': _('Movimientos BBVA Importados'),
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'list,form',
            'domain': [('id', 'in', created_move_ids)],
            'context': {'create': False},
        }

    def _prepare_move_lines(self, amount, journal, concept):
        """
        Prepara las líneas del asiento: 
        1. Línea de Banco (Cuenta del Diario)
        2. Línea de Contrapartida (Cuenta de Suspenso del Diario o cuenta por defecto)
        """
        # Cuenta de Banco del Diario
        bank_account = journal.default_account_id
        # Cuenta de Suspenso (estándar en Odoo 17+)
        suspense_account = getattr(journal, 'suspense_account_id', bank_account)
        
        if not bank_account or not suspense_account:
            raise ValidationError(_("El diario %s debe tener configuradas las cuentas bancarias y de suspenso.") % journal.name)

        # Líneas: una debe ser deudor y otra acreedor
        # Si amount > 0 (Ingreso): Banco (Debe) vs Suspenso (Haber)
        # Si amount < 0 (Egreso): Suspenso (Debe) vs Banco (Haber)
        
        return [
            (0, 0, {
                'name': concept,
                'account_id': bank_account.id,
                'debit': amount if amount > 0 else 0.0,
                'credit': -amount if amount < 0 else 0.0,
            }),
            (0, 0, {
                'name': _('Contrapartida: %s') % concept,
                'account_id': suspense_account.id,
                'debit': -amount if amount < 0 else 0.0,
                'credit': amount if amount > 0 else 0.0,
            }),
        ]
