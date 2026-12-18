import logging
from odoo.exceptions import ValidationError
from odoo import models, fields, api
_logger = logging.getLogger(__name__)
class kitchen_arnau_menu(models.Model):
     _name = 'kitchen_arnau.menu'
     _description = 'Menús de platos'

     name = fields.Char(string='Nombre', help='Introduce aqui el nombre del menú')
     description = fields.Text(string='Descripción', help='Introduce aqui la descripción del menú')
     menu_type = fields.Selection(
          string='Tipo de menú',
          selection=[
               ('daily', 'Diario'),
               ('weekend', 'Fin de semana'),
               ('tasting', 'Degustación')],
          default='daily',
          help='Selecciona el tipo de menú')

     start_date = fields.Date(
          string='Fecha de inicio',
          required=True,
          default=fields.Date.context_today,
          help='Introduce aqui la fecha de inicio del menú')
     
     end_date = fields.Date(
          string='Fecha de finalización',
          help='Introduce aqui la fecha de finalización del menú')

     is_active = fields.Boolean(string='Activo', default=True, help='Marca esta casilla si el menú está activo')
     total_price = fields.Float(string='Precio total', digits=(10, 2), compute='_compute_total_price', store=True, help='Precio total del menú')

     dish_ids = fields.Many2many(
          'kitchen_arnau.dish',
          string="Platos del menú",
          help="Platos que se incluyen en este menú")

     user_id = fields.Many2one(
     'res.users',
     string="Responsable",
     default=lambda self: self.env.user,
     help="Persona responsable de la tarea")


     @api.depends('dish_ids.final_price')
     def _compute_total_price(self):
          for menu in self:
               prices = menu.dish_ids.mapped('final_price')
               menu.total_price = sum(prices)

     @api.constrains('start_date', 'end_date')
     def _check_dates(self):
          for menu in self:
               if menu.start_date and menu.end_date and menu.start_date > menu.end_date:
                    raise ValidationError(
                         "La fecha de inicio no puede ser posterior a la fecha de finalización.")