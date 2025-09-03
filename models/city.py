from odoo import models, fields


class City(models.Model):
    _name = 'res.city'
    _description = 'City'

    name = fields.Char(string='City Name', required=True)
    country_id = fields.Many2one(
        'res.country',
        string="Country",
        required=True
    )


class ResPartner(models.Model):
    _inherit = 'res.partner'

    city_id = fields.Many2one('res.city',
                              string="City",
                              domain="[('country_id', '=', country_id)]"
                              )
