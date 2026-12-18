from datetime import timedelta

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Sprint(models.Model):
    _name = 'tasks_arnau.sprint'
    _description = 'Sprints de Desarrollo'

    _name_unique = models.Constraint(
        'UNIQUE(name)',  
        "Ya existe un sprint con ese nombre.")

    name = fields.Char(string='Nombre')
    description = fields.Text(string='Descripción')
    
    
    start_date = fields.Date(
    string='Fecha de inicio',
    required=True,
    help='Introduce aqui la fecha de inicio de la tarea')
    
    end_date = fields.Date(
    string='Fecha de finalización',
    help='Introduce aqui la fecha de finalización de la tarea')

    duration = fields.Integer(
        string='Duración (días)',
        default=14,
        help='Introduce aqui la duración del sprint en días')
    
    task_ids = fields.One2many(
        'tasks_arnau.task',
        'sprint_id',
        string="Tareas del sprint")

    # CAMPOS COMPUTADOS
    @api.depends('start_date', 'duration')
    def _compute_end_date(self):
        for sprint in self:
            if sprint.start_date and sprint.duration:
                sprint.end_date = sprint.start_date + timedelta(days=sprint.duration)
            else:
                sprint.end_date = False

    # api constraints
    @api.constrains('duration')    
    def _check_duration(self): 
        for sprint in self:     
            if sprint.duration < 1 or sprint.duration > 30:          
                raise ValidationError(
                    "La duración del sprint debe estar entre 1 y 30 días.")