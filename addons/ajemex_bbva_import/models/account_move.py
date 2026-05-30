from odoo import models, fields

class AccountMove(models.Model):
    _inherit = 'account.move'

    bbva_import_hash = fields.Char(string='BBVA Import Hash', copy=False, index=True)
