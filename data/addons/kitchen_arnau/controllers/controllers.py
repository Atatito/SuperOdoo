# from odoo import http


# class KitchenArnau(http.Controller):
#     @http.route('/kitchen_arnau/kitchen_arnau', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/kitchen_arnau/kitchen_arnau/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('kitchen_arnau.listing', {
#             'root': '/kitchen_arnau/kitchen_arnau',
#             'objects': http.request.env['kitchen_arnau.kitchen_arnau'].search([]),
#         })

#     @http.route('/kitchen_arnau/kitchen_arnau/objects/<model("kitchen_arnau.kitchen_arnau"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('kitchen_arnau.object', {
#             'object': obj
#         })

