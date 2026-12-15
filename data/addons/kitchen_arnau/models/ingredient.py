from odoo import models, fields, api

class kitchen_arnau_ingredient(models.Model):
     _name = 'kitchen_arnau.ingredient'
     _description = 'Ingredientes de los platos'

     name = fields.Char(string='Nombre', help='Introduce aqui el nombre del ingrediente')
     is_allergen = fields.Boolean(string='Es alérgeno', default=False, help='Marca esta casilla si el ingrediente es un alérgeno')
     description = fields.Text(string='Descripción', help='Introduce aqui la descripción del ingrediente')
     dish_ids = fields.One2many(
          'kitchen_arnau.dish',
          'sprint_id',
          string="Platos de la categoría",
          )
     many2many_dish_ids = fields.Many2many(
          'kitchen_arnau.dish',
          string="Platos que contienen este ingrediente",
          help="Platos que contienen este ingrediente")

#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

