from odoo import models,fields,api
from datetime import datetime

class Order(models.Model):
    _name = "ecommerce1.order"
    _description = "Order"

    customer_id = fields.Many2one("ecommerce1.customer")
    delivery_date =fields.Date(string="yetkazib berish vaqti",required=True)
    left_date=fields.Integer(compute="_compute_left_date")
    product_ids=fields.One2many("ecommerce1.product","order_id")
    product_count=fields.Integer(compute="_compute_product_count")

    @api.depends("left_date")
    def _compute_left_date(self):
        for record in self:
            record.left_date=f"{(record.delivery_date-datetime.now()).month} oy {(record.delivery_date-datetime.now()).day} kun qoldi"



    @api.depends("product_ids")
    def _compute_product_count(self):
        for record in self:
            record.product_count=len(record.product_ids)