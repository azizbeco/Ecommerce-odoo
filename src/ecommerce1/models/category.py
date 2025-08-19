from odoo import models,fields,api

class Category(models.Model):
    _name = "ecommerce1.category"
    _description = "Category"

    name = fields.Char(string="Mahsulot categoriyasini kiriting")
    product_ids = fields.One2many(comodel_name="ecommerce1.product",inverse_name="category_id")
    detail_count = fields.Integer(compute="_compute_detail_count",store=True)

    @api.depends("product_ids")
    def _compute_detail_count(self):
        for record in self:
            record.detail_count=len(record.product_ids)
