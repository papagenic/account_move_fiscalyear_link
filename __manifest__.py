{
    "name": "Account Move Fiscal Year Link",
    "summary": "Adds a computed fiscal year field (fiscalyear_id) to account.move",
    "version": "16.0.1.0.1",
    "category": "Accounting",
    "author": "Papagenic/ChatGPT / OCA Community",
    "website": "https://github.com/OCA/account-financial-tools",
    "license": "AGPL-3",
    "depends": [
        "account",
        "account_fiscal_year",
    ],
    "data": [
        "views/account_move_views.xml",  
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
    "post_init_hook": "post_init_hook",
    "uninstall_hook": "uninstall_restore_invoice_report",
}