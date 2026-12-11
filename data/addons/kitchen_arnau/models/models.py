from odoo import models, fields, api


class kitchen_arnau(models.Model):
     _name = 'kitchen_arnau.dish'
     _description = 'Como espaguetis con albondigas paro me dejo las albondigas para el final, solo me queda la ultima albondiga'

     name = fields.Char(string='Nombre', help='Introduce aqui el nombre del plato')
     description = fields.Text(string='Descripción', help='Introduce aqui la descripción del plato')
     price = fields.Float(string='Precio', digits=(10, 2), help='Introduce aqui el precio del plato')
     prepare_time = fields.Integer(string='Tiempo de preparación (minutos)', help='Introduce aqui el tiempo de preparación del plato')
     available = fields.Boolean(string='Disponible', default=True, help='Marca esta casilla si el plato esta disponible')

     sprint_id = fields.Many2one(
               'kitchen_arnau.category',
               string="Categoría",
               ondelete='set null',
               help="category al que pertenece esta plato")

class kitchen_arnau(models.Model):
     _name = 'kitchen_arnau.category'
     _description = 'Categorías de platos'

     name = fields.Char(string='Nombre', help='Introduce aqui el nombre de la categoría')

     dish_ids = fields.One2many(
          'kitchen_arnau.dish',
          'sprint_id',
          string="Platos de la categoría")

#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

