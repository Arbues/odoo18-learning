{
    'name': 'AJEMEX - Importador de Extractos BBVA',
    'version': '18.0.1.0.0',
    'summary': 'Procesa texto crudo de estados de cuenta BBVA e inyecta movimientos contables.',
    'category': 'Accounting',
    'author': 'AJEMEX / Opencode',
    'depends': ['account', 'l10n_mx'],
    'data': [
        'security/ir.model.access.csv',
        'wizard/bbva_import_wizard_views.xml',
        'views/menu_actions.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
