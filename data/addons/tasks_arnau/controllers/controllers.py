# from odoo import http


# class TasksArnau(http.Controller):
#     @http.route('/tasks_arnau/tasks_arnau', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tasks_arnau/tasks_arnau/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tasks_arnau.listing', {
#             'root': '/tasks_arnau/tasks_arnau',
#             'objects': http.request.env['tasks_arnau.tasks_arnau'].search([]),
#         })

#     @http.route('/tasks_arnau/tasks_arnau/objects/<model("tasks_arnau.tasks_arnau"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tasks_arnau.object', {
#             'object': obj
#         })

