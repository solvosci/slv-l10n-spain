# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html

def uninstall_hook(env):
    line60 = env.ref(
        "l10n_es_aeat_mod303.aeat_mod303_2024_10_map_line_60",
        raise_if_not_found=False,
    )
    line83 = env.ref(
        "l10n_es_aeat_mod303.aeat_mod303_2024_10_map_line_83",
        raise_if_not_found=False,
    )
    tax = env.ref("l10n_es_aeat_mod303.s_iva0_art22", raise_if_not_found=False)
    if line60 and line83 and tax:
        line60.write({"tax_xmlid_ids": [(3, tax.id)]})
        line83.write({"tax_xmlid_ids": [(4, tax.id)]})
