# © 2026 Solvos Consultoría Informática (<http://www.solvos.es>)
# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html

from odoo import _, models, api, fields


class StockPickingType(models.Model):
    _inherit = 'stock.picking.type'

    deca_required = fields.Boolean(
        string="DeCA required",
        compute="_compute_deca_required",
        store=True,
        readonly=False
    )

    @api.depends("code", "company_id.deca_enabled")
    def _compute_deca_required(self):
        required = self.filtered(lambda x: x.code == 'outgoing' and x.company_id.deca_enabled)
        not_required = self - required
        required.deca_required = True
        not_required.deca_required = False
