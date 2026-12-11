# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html
{
    "name": "AEAT model 303: IVA 0 Art. 22",
    "summary": """
        By default, the 'IVA 0 Art. 22' tax is in field 83 of the AEAT 303.
        This addon moves this tax to field 60.
    """,
    "author": "Solvos",
    "license": "AGPL-3",
    "version": "18.0.1.0.0",
    'category': "Operations/Sale",
    "website": "https://github.com/solvosci/slv-sale",
    "depends": ["l10n_es_aeat_mod303"],
    "data": [
        "data/l10n_es_aeat_map_tax_line.xml",
    ],
    "uninstall_hook": "uninstall_hook",
    'installable': True,
}
