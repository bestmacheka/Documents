{
    'name': 'Change Management',
    'version': '1.0',
    'summary': 'Module for managing change requests and approvals',
    'author': 'Your Name',
    'category': 'Project',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/change_request_views.xml',
    ],
    'installable': True,
    'application': True,
}
