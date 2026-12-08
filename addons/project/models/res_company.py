from odoo import _, api, fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    project_rename_analytic_account = fields.Boolean(
        "Rename Analytic Account",
        default=True,
        help="Rename Analytic Account when renaming Project",
    )