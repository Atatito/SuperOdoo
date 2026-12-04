# hola_mundo_v2/__manifest__.py

{
    'name': 'Hola Mundo V2',
    'version': '1.0',
    'summary': 'Módulo básico de ejemplo',
    'description': 'Este es un módulo de ejemplo que no hace nada, solo sirve como plantilla.',
    'author': 'Arnau',
    'category': 'Tools',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': ['security/ir.access.csv',
             'views/hola_view.xml'
             ],
    'installable': True,
    'application': True,
    'auto_install': False,
}