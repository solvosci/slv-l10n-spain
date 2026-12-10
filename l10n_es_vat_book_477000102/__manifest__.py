# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html

{
    'name': "l10n_es_vat_book_477000102",
    'version': '17.0.1.0.0',
    'category': 'Accounting',
    'summary': """
        To install this addon, the “account_common_477” account must exist.
        Replaces default account 'account_common_477' by new account, 'account_477000102', to the AEAT vat book map
    """,
    'author': 'Solvos',
    'license': 'AGPL-3',
    'depends': ['l10n_es_vat_book'],
    'data': [
        "data/aeat_vat_book_map_line.xml",
    ],
    "uninstall_hook": "uninstall_hook",
    'installable': True,
}
