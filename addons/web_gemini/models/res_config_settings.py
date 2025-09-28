from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    gemini_api_key = fields.Char(string="Gemini API Key", config_parameter="web_gemini.api_key")
