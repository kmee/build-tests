from odoo import fields, models


class BuildTest(models.Model):
    _name = "build.test"
    _description = "Build Test"

    name = fields.Char(string="Name", required=True)
    active = fields.Boolean(string="Active", default=True)
    note = fields.Text(string="Note")
