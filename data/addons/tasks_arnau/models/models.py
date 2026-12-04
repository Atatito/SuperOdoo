from odoo import models, fields, api


class Task(models.Model):
     _name = 'tasks_arnau.task'
     _description = 'Tareas De Desarrollo'

     name = fields.Char(string='Nombre')
     description = fields.Text(string='Descripción')


#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

