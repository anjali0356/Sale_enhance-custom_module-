{
    'name': 'Sale Enhancement',
    'version': '16.0.1.0.0',
    'summary': 'Extend Sales with deadline, priority, validations, cron and portal filters.',
    'depends': ['sale_management', 'portal'],
    'data': [
        'security/sale_enhancement_security.xml',
        'security/ir.model.access.csv',
        'views/sale_order_view.xml',
        'views/res_partner_view.xml',
        'data/cron_overdue_compute.xml',
        'data/server_actions.xml',
        'views/portal_templates.xml',
    ],
    'installable': True,
    'application': False,
}