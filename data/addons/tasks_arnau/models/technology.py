from datetime import timedelta

from odoo import models, fields, api


class Technology(models.Model):
     _name = 'tasks_arnau.technology'
     _description = 'Tecnologías de Desarrollo'

     imagen= fields.Image(
          string='Logo',
          help='Introduce aqui el logo de la tecnología'
          )

     technology_ids = fields.Many2many(
          'tasks_arnau.task',
          string="Tecnologías",
          help="Tecnologías que se usan en esta tarea")


