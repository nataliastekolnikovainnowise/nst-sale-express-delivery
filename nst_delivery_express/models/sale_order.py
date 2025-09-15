from odoo import models, fields

class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    is_express = fields.Boolean(string="Express Delivery", default=False)


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        res = super().action_confirm()

        for order in self:
            pickings = order.picking_ids.filtered(lambda p: p.state not in ['done', 'cancel'])
            if not pickings:
                continue

            picking = pickings[0]

            # создаём новый picking для express
            express_picking = picking.copy({
                "move_ids": [],
                "origin": f"{order.name} (Express)",
            })

            for move in picking.move_ids:
                if move.sale_line_id.is_express:
                    move.write({"picking_id": express_picking.id})

        return res
