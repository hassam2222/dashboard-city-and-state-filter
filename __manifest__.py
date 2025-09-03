{
    'name': "Spreadsheet Custom Filters",
    'version': '1.0',
    'depends': ['spreadsheet', 'sale', 'spreadsheet_dashboard_sale', 'spreadsheet_dashboard_account',
                'spreadsheet_dashboard', 'contacts', 'base'],
    'data': [
        "data/dashboard.xml",
        'security/ir.model.access.csv',
        'views/city.xml',
        'views/change_cityfield_insale.xml'
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
