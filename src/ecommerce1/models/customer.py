from odoo import models,fields,api
import datetime

class Customer(models.Model):
    _name="ecommerce1.customer"
    _description="Customer"

    name =fields.Char(string="Ism",required=True)
    surname = fields.Char(string="Familiya",required=True)
    father_name=fields.Char(string="Otasini ismi",required=True)
    full_name=fields.Char(compute="_compute_full_name",store=True)
    short_name = fields.Char(compute="_compute_short_name")
    birth_date = fields.Date(string="Tug'ilgan sana",required=True)
    birthday_count = fields.Integer(compute="_compute_birthday_count",store=True)
    gmail = fields.Char(string="Gmail",required=True)

    country=fields.Text(string="Davlat",required=True)
    region=fields.Text(string="Viloyat",required=True)
    street=fields.Text(string="Ko'cha",required=True)
    full_address=fields.Text(compute="_compute_full_address")

    order_ids = fields.One2many("ecommerce1.order","customer_id")

    @api.depends("name","surname","father_name")
    def _compute_full_name(self):
        for record in self:
            record.full_name = f"{record.name} {record.surname} {record.father_name} o'g'li"

    @api.depends("name", "surname", "father_name")
    def _compute_full_name(self):
        for record in self:
            record.full_name = f"{record.name[0]}{record.surname[0]}{record.father_name[0]}"

    @api.depends("birth_date")
    def _compute_birthday_count(self):
        for record in self:
            record.birthday_count=f"{(datetime.now()-record.birth_date).year} yil {(datetime.now()-record.birth_date).month} oy {(datetime.now()-record.birth_date).day} kun"


    @api.depends("country","region","street")
    def __compute_full_address(self):
        for record in self:
            record.full_address =f"{record.street},{record.region},{record.country}"

