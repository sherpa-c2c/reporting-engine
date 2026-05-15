# Copyright 2023 Camptocamp
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).
from odoo import api, models


class Board(models.AbstractModel):
    _inherit = "board.board"

    @api.model
    def get_view(self, view_id=None, view_type="form", **options):
        """Apply a shared dashboard custom view when the user has no personal one."""
        res = super().get_view(view_id=view_id, view_type=view_type, **options)
        if res.get("custom_view_id"):
            return res
        shared_custom_view = self.env["ir.ui.view.custom"].sudo().search(
            [("user_id", "=", False), ("ref_id", "=", view_id)], limit=1
        )
        if shared_custom_view:
            res.update(
                {
                    "custom_view_id": shared_custom_view.id,
                    "arch": self._arch_preprocessing(shared_custom_view.arch),
                }
            )
        return res
