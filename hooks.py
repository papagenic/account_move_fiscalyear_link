import logging
from odoo import api, tools, SUPERUSER_ID

_logger = logging.getLogger(__name__)

def uninstall_restore_invoice_report(cr, registry):
    """Automatically restore the original SQL view of account.invoice.report."""
    env = api.Environment(cr, SUPERUSER_ID, {})
    try:
        report_model = env['account.invoice.report']
        _logger.warning(">>> Restoring original SQL view for account.invoice.report")
        report_model.init()  # Recreate the stock Odoo view
    except Exception as e:
        _logger.error("Failed to restore account.invoice.report view: %s", e)

def post_init_hook(cr, registry):
    env = api.Environment(cr, SUPERUSER_ID, {})

    # 1. Backfill fiscalyear_id on existing account.move records
    env["account.move"].search([])._compute_fiscalyear_id()
    _logger.info("✅ Fiscal year recomputed for all account.move records")

    # 2. Rebuild the account.invoice.report SQL view
    model = env["account.invoice.report"]
    tools.drop_view_if_exists(cr, model._table)
    cr.execute(f"""
        CREATE OR REPLACE VIEW {model._table} AS (
            {model._select()}
            {model._from()}
        )
    """)
    _logger.info("✅ account.invoice.report SQL view rebuilt with fiscalyear_id column")
