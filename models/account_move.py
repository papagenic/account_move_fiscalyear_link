from odoo import api, fields, models

class AccountMove(models.Model):
    _inherit = "account.move"

    fiscalyear_id = fields.Many2one(
        comodel_name="account.fiscal.year",
        string="Fiscal Year",
        compute="_compute_fiscalyear_id",
        store=True,
        index=True,
        readonly=True,
    )

    @api.depends("invoice_date", "date")
    def _compute_fiscalyear_id(self):
        FiscalYear = self.env["account.fiscal.year"]
        for move in self:
            date = move.invoice_date or move.date
            fy = False
            if date:
                fy = FiscalYear.search([
                    ("date_from", "<=", date),
                    ("date_to", ">=", date)
                ], limit=1)
            move.fiscalyear_id = fy.id if fy else False