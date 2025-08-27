from odoo import models, fields, api

class ChangeRequest(models.Model):
    _name = 'change.request'
    _description = 'Change Request'

    name = fields.Char(string='Title', required=True)
    description = fields.Text(string='Description')
    requester_id = fields.Many2one('res.users', string='Requested By', default=lambda self: self.env.user)
    date_requested = fields.Datetime(string='Date Requested', default=fields.Datetime.now)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('implemented', 'Implemented')
    ], string='Status', default='draft')
