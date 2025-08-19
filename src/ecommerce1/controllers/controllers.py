# -*- coding: utf-8 -*-
# from odoo import http


# class Ecommerce(http.Controller):
#     @http.route('/ecommerce1/ecommerce1', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/ecommerce1/ecommerce1/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('ecommerce1.listing', {
#             'root': '/ecommerce1/ecommerce1',
#             'objects': http.request.env['ecommerce1.ecommerce1'].search([]),
#         })

#     @http.route('/ecommerce1/ecommerce1/objects/<model("ecommerce1.ecommerce1"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('ecommerce1.object', {
#             'object': obj
#         })

