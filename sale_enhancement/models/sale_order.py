from odoo import models, fields, api
from datetime import date, timedelta
from odoo.exceptions import ValidationError

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    delivery_deadline = fields.Date(string="Delivery Deadline")
    priority_level = fields.Selection([
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ], default='medium')

    is_deadline_overdue = fields.Boolean(compute="_compute_is_overdue", store=True)
    deadline_delay_days = fields.Integer(compute="_compute_is_overdue", store=True)

    customer_rating = fields.Float(default=0.0)

    @api.onchange('partner_id')
    def _onchange_partner_rating(self):
        if self.partner_id:
            self.customer_rating = self.partner_id.customer_rating

    @api.depends('delivery_deadline')
    def _compute_is_overdue(self):
        today = date.today()
        for rec in self:
            if rec.delivery_deadline and today > rec.delivery_deadline:
                rec.is_deadline_overdue = True
                rec.deadline_delay_days = (today - rec.delivery_deadline).days
            else:
                rec.is_deadline_overdue = False
                rec.deadline_delay_days = 0

    def action_confirm(self):
        for rec in self:
            if not rec.delivery_deadline:
                raise ValidationError("Please set a Delivery Deadline before confirming the order.")

            if rec.priority_level == 'high':
                if rec.delivery_deadline > (rec.date_order.date() + timedelta(days=3)):
                    raise ValidationError("High priority orders must have a deadline within 3 days.")

            if rec.customer_rating < 0 or rec.customer_rating > 5:
                raise ValidationError("Customer rating must be between 0 and 5.")

        return super().action_confirm()

    def cron_compute_overdue_orders(self):
        orders = self.search([])
        for rec in orders:
            rec._compute_is_overdue()

    def action_extend_deadline(self):
        for rec in self:
            if rec.delivery_deadline:
                rec.delivery_deadline += timedelta(days=3)
                rec.message_post(body="Deadline extended by 3 days.")

