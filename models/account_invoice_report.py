from odoo import fields, models,tools
import logging

_logger = logging.getLogger(__name__)

_logger.warning(">>> Loading AccountInvoiceReport extension from account_move_fiscalyear_link")

class AccountInvoiceReport(models.Model):
    _inherit = 'account.invoice.report'

    # New column exposed by the SQL view
    fiscalyear_id = fields.Many2one(
        'account.fiscal.year', string='Fiscal Year', readonly=True
    )

    
    def _select(self):
        _logger.warning("+++++++++++++++++++++++++++++++++++++++++++++Executing _select() patch for AccountInvoiceReport")
        # Select our column from the account.move alias (usually 'am')
        return super()._select() + ", move.fiscalyear_id as fiscalyear_id"

    def _from(self):
        # We already select from account_move as alias 'am' in the base report.
        # No extra join needed because fiscalyear_id is a real column on account.move.
        return super()._from()

    def _group_by(self):
        # Group by our added column
        return super()._group_by() + ", move.fiscalyear_id"