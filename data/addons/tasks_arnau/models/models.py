from odoo import models, fields, api


class Task(models.Model):
     _name = 'tasks_arnau.task'
     _description = 'Tareas De Desarrollo'

     name = fields.Char(string='Nombre')
     description = fields.Text(string='Descripción')

     start_date = fields.Date(
     string='Fecha de inicio',
     required=True,
     help='Introduce aqui la fecha de inicio de la tarea')

     end_date = fields.Date(
     string='Fecha de finalización',
     help='Introduce aqui la fecha de finalización de la tarea')

     id_done = fields.Boolean(
     string='Tarea completada',
     help='Marca esta casilla si la tarea ha sido completada')

     priority = fields.Selection(
     string='Prioridad',
     selection=[
          ('low', 'Baja'),
          ('medium', 'Media'), 
          ('high', 'Alta')],
     default='medium',
     help='Selecciona la prioridad de la tarea')

     sprint_id = fields.Many2one(
          'tasks_arnau.sprint',
          string="Sprint",
          ondelete='set null',
          help="Sprint al que pertenece esta tarea")
     technology_ids = fields.Many2many(
          'tasks_arnau.technology',
          string="Tecnologías",
          help="Tecnologías que se usan en esta tarea")




class Sprint(models.Model):

    


     _name = 'tasks_arnau.sprint'
     _description = 'Sprints de Desarrollo'

     name = fields.Char(string='Nombre')
     description = fields.Text(string='Descripción')
     
     
     start_date = fields.Date(
     string='Fecha de inicio',
     required=True,
     help='Introduce aqui la fecha de inicio de la tarea')
     
     end_date = fields.Date(
     string='Fecha de finalización',
     help='Introduce aqui la fecha de finalización de la tarea')

     task_ids = fields.One2many(
          'tasks_arnau.task',
          'sprint_id',
          string="Tareas del sprint")


class Technology(models.Model):
     _name = 'tasks_arnau.technology'
     _description = 'Tecnologías de Desarrollo'

     imagen= fields.Image(
          string='Logo',
         # max_width=256,
         # max_height=256,
          help='Introduce aqui el logo de la tecnología'
          )

     technology_ids = fields.Many2many(
          'tasks_arnau.task',
          string="Tecnologías",
          help="Tecnologías que se usan en esta tarea")


