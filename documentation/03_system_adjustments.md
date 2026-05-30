# 03. Ajustes de Sistema y UX

## Interfaz de Usuario (UI)
- **Secuencia de Menú:** El menú raíz de AJEMEX se configuró con `sequence="99"` para evitar conflictos con la acción por defecto del módulo de Facturación/Contabilidad. Esto asegura que al hacer clic en el icono de la App, Odoo abra el Tablero estándar.
- **Vistas:** Se actualizaron las definiciones de `tree` a `list` para cumplir con los estándares de Odoo 18.

## Seguridad y Permisos
- **Visibilidad de Apuntes:** Se identificó que la pestaña `aml_tab` (Apuntes Contables) en `account.move` requiere el grupo `account.group_account_readonly`.
- **Acceso Mitchell Admin:** Se forzó la inclusión del usuario administrador en este grupo técnico mediante comandos MCP para garantizar visibilidad total de los movimientos de Debe/Haber durante la fase de desarrollo.

## Acciones de Ventana
- Se creó una acción con dominio dinámico `[('bbva_import_hash', '!=', False)]` para que el menú de "Historial" solo muestre registros creados por este importador.
