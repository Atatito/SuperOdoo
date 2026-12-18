from datetime import timedelta
import logging
from odoo import models, fields, api
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)


class Task(models.Model):
     _name = 'tasks_arnau.task'
     _description = 'Tareas De Desarrollo'

     name = fields.Char(string='Nombre')
     description = fields.Text(string='Descripción')

     code = fields.Char(
     string="Código",
     compute="_compute_code",
     help="Código generado automáticamente a partir del sprint")

     start_date = fields.Date(
     string='Fecha de inicio',
     default=fields.Datetime.now,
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

     def _default_sprint(self):
          sprint = self.env['tasks_arnau.sprint'].search(
               [('start_date', '<=', fields.Datetime.now()),
               ('end_date', '>=', fields.Datetime.now())],
               order='start_date', limit=1)
          if not sprint:
               _logger.warning("No hay ningún sprint en curso: la tarea se crea sin sprint")
          return sprint

     sprint_id = fields.Many2one(
          'tasks_arnau.sprint',
          string="Sprint",
          ondelete='set null',
          default=_default_sprint,
          help="Sprint al que pertenece esta tarea")
     
     technology_ids = fields.Many2many(
          'tasks_arnau.technology',
          string="Tecnologías",
          help="Tecnologías que se usan en esta tarea")

     user_id = fields.Many2one(
     'res.users',
     string="Responsable",
     default=lambda self: self.env.user,
     help="Persona responsable de la tarea")

     # CAMPOS COMPUTADOS
     @api.depends('sprint_id.name')
     def _compute_code(self):
      for task in self:
          if not task._origin.id:       
            task.code = False  
          elif not task.sprint_id:      
             task.code = "TSK_" + str(task._origin.id)  
          else:          
            task.code = task.sprint_id.name.upper() + "_" + str(task._origin.id)

     #API CONSTRAINTS
     @api.constrains('start_date', 'end_date')
     def _check_dates(self):
      for task in self:
          if task.end_date and task.end_date < task.start_date:
               raise ValidationError("La fecha de finalización no puede ser anterior a la fecha de inicio.")