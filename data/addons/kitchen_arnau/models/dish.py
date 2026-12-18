import logging
from odoo.exceptions import ValidationError
from odoo import models, fields, api

_logger = logging.getLogger(__name__)
class kitchen_arnau_dish(models.Model):
     _name = 'kitchen_arnau.dish'
     _unique_name = models.Constraint(
             'UNIQUE(name)',  
             "Ya existe un plato con ese nombre.")
     
     _description = 'Como espaguetis con albondigas paro me dejo las albondigas para el final, solo me queda la ultima albondiga'
     code = fields.Char(compute='_compute_code', string='Código')
     name = fields.Char(string='Nombre', help='Introduce aqui el nombre del plato')
     description = fields.Text(string='Descripción', help='Introduce aqui la descripción del plato')
     price = fields.Float(string='Precio', digits=(10, 2), help='Introduce aqui el precio del plato')
     price_with_vat = fields.Float(string='Precio con IVA', digits=(10, 2), compute='_compute_price_with_vat', store=True, help='Precio del plato con IVA incluido')
     discount = fields.Float(string='Descuento (%)', digits=(5, 2), help='Introduce aqui el descuento aplicado al plato')
     final_price = fields.Float(string='Precio final', digits=(10, 2), compute='_compute_final_price', store=True, help='Introduce aqui el precio final del plato')
     preparation_time = fields.Integer(string='Tiempo de preparación (minutos)', help='Introduce aqui el tiempo de preparación del plato')
     available = fields.Boolean(string='Disponible', default=True, help='Marca esta casilla si el plato esta disponible')


     def _default_category(self):
                    category = self.env['kitchen_arnau.category'].search(
                         [('name', '=', 'Sin Categoria')],
                         order='start_date', limit=1)
                    if not category:
                         _logger.warning("No hay ninguna categoría en curso: la tarea se crea sin categoría")
                    return category

     category_id = fields.Many2one(
               'kitchen_arnau.category',
               string="Categoría",
               default=_default_category,
               ondelete='set null',
               help="category al que pertenece esta plato")

     ingredient_ids = fields.Many2many(
          'kitchen_arnau.ingredient',
          string="Ingredientes",
          help="Ingredientes que se usan en este plato")

     menu_ids = fields.Many2many(
          'kitchen_arnau.menu',
          string="Menús",
          help="Menús en los que se incluye este plato")

     def _compute_code(self):
          for dish in self:
               if not dish.id:
                    dish.code = False
               elif dish.category_id:
                    dish.code = dish.category_id.name[:3].upper() + str(dish.id)
               else:
                    dish.code = "PLT_" + str(dish.id)

     @api.depends('price')
     def _compute_price_with_vat(self):
          for dish in self:
               if dish.price:
                    dish.price_with_vat = dish.price * 1.1  # Assuming a VAT rate of 21%
               else:
                    dish.price_with_vat = 0.0

     @api.depends('price_with_vat', 'discount')
     def _compute_final_price(self):
          for dish in self:
               if dish.price_with_vat and dish.discount:
                    dish.final_price = dish.price_with_vat * (1 - dish.discount/100) 
               elif dish.price_with_vat:
                    dish.final_price = dish.price_with_vat
               else:
                    dish.final_price = 0.0

     @api.constrains('price')    
     def _check_duration(self): 
               for dish in self:     
                    if dish.price < 0 :          
                         raise ValidationError(
                              "El precio del plato debe ser mayor que 0.")

     @api.constrains('preparation_time')    
     def _check_prep_time(self): 
               for dish in self:     
                    if dish.preparation_time < 0 or  dish.preparation_time > 240:          
                         raise ValidationError(
                              "El tiempo de preparación del plato debe ser entre 1 y 240 minutos.")

     @api.constrains('discount')    
     def _check_discount(self): 
               for dish in self:     
                    if dish.discount < 0 or dish.discount > 100:          
                         raise ValidationError(
                              "El descuento del plato debe ser entre 0 y 100.")
    