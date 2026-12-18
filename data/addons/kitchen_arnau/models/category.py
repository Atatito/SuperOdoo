from odoo import models, fields, api

class kitchen_arnau_category(models.Model):
     _name = 'kitchen_arnau.category'
     _description = 'Categorías de platos'

     name = fields.Char(string='Nombre', help='Introduce aqui el nombre de la categoría')

     dish_ids = fields.One2many(
          'kitchen_arnau.dish',
          'category_id',
          string="Platos de la categoría",
          )

#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

