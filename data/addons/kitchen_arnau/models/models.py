from odoo import models, fields, api


class kitchen_arnau(models.Model):
     _name = 'kitchen_arnau.dish'
     _description = 'Como espaguetis con albondigas paro me dejo las albondigas para el final, solo me queda la ultima albondiga'

     name = fields.Char(string='Nombre')
     description = fields.Text(string='Descripción')
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

