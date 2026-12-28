# Copyright 2021 Camptocamp SA
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html)

from odoo import fields, models


class StockMoveLine(models.Model):
    _inherit = "stock.move.line"

    position_sale_line = fields.Char(
        related="move_id.position_sale_line", string="Position"
    )

    def _get_aggregated_properties(self, move_line=False, move=False):
        """Override to add the position to the aggregation key."""
        properties = super()._get_aggregated_properties(move_line=move_line, move=move)
        position_sale_line = properties["move"].position_sale_line
        properties["position_sale_line"] = position_sale_line
        if position_sale_line:
            # Prepended, as the key of a move has to remain a prefix of the keys of its
            # lines, which end with the package: the ordered quantities rely on this.
            properties["line_key"] = f"{position_sale_line}_{properties['line_key']}"
        return properties
