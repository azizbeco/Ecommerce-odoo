from odoo import models,fields,api
from slugify import slugify

class Product(models.Model):
    _name = "ecommerce1.product"
    _description = "Product"

    name = fields.Char(string="Mahsulot nomini kiriting" ,required=True)
    slug = fields.Char(compute="_compute_slug",store=True)
    category_id =fields.Many2one("ecommerce1.category")
    selling_price=fields.Integer(string="Sotuv narxi",required=True)
    tannarxi = fields.Integer(string="Tannarxi")
    benefit= fields.Integer(compute="_compute_benefit",store=True)
    tall=fields.Integer(string="Bo'yi",required=True)
    width = fields.Integer(string="Eni",required=True)
    height = fields.Integer(string="Balandlik",required=True)
    size = fields.Integer(compute="_compute_size",store=True)

    order_id=fields.Many2one("ecommerce1.order")




    @api.depends("name")
    def _compute_slug(self):
        for record in self:
            record.slug = slugify(record.name)

    @api.depends("selling_price","tannarxi")
    def _compute_benefit(self):
        for record in self:
            record.benefit = ((record.selling_price-record.tannarxi)/record.tannarxi)*100

    @api.depends("tall","width","height")
    def _compute_size(self):
        for record in self:
            record.size = record.tall*record.width*record.height


