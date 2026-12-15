from odoo import models, fields, api


class kitchen_arnau_dish(models.Model):
     _name = 'kitchen_arnau.dish'
     _description = 'Como espaguetis con albondigas paro me dejo las albondigas para el final, solo me queda la ultima albondiga'
     code = fields.Char(compute='_compute_code', string='Código')
     name = fields.Char(string='Nombre', help='Introduce aqui el nombre del plato')
     description = fields.Text(string='Descripción', help='Introduce aqui la descripción del plato')
     price = fields.Float(string='Precio', digits=(10, 2), help='Introduce aqui el precio del plato')
     price_with_vat = fields.Float(string='Precio con IVA', digits=(10, 2), compute='_compute_price_with_vat', store=True, help='Precio del plato con IVA incluido')
     discount = fields.Float(string='Descuento (%)', digits=(5, 2), help='Introduce aqui el descuento aplicado al plato')
     final_price = fields.Float(string='Precio final', digits=(10, 2), compute='_compute_final_price', store=True, help='Introduce aqui el precio final del plato')
     prepare_time = fields.Integer(string='Tiempo de preparación (minutos)', help='Introduce aqui el tiempo de preparación del plato')
     available = fields.Boolean(string='Disponible', default=True, help='Marca esta casilla si el plato esta disponible')

     sprint_id = fields.Many2one(
               'kitchen_arnau.category',
               string="Categoría",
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
               if not dish._origin.id:       
                    dish.code = False  
               elif not dish.sprint_id:      
                    dish.code = str(dish.category_id.name[:3].upper()) + str(dish._origin.id)  
               else:          
                    dish.code = "PLT_" + str(dish._origin.id)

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

#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

