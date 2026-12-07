# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html

def uninstall_hook(env):
    line = env.ref(
        "l10n_es_vat_book.aeat_vat_book_map_line_p_iva",
        raise_if_not_found=False,
    )
    account = env.ref("l10n_es_vat_book.common_477", raise_if_not_found=False)
    if line and account:
        line.write({"excluded_account_xmlid_id": account.id})
