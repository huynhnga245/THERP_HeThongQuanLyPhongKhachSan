from odoo import models, fields, api
from odoo.exceptions import ValidationError

class HotelTienIch(models.Model):
    _name = 'khachsan.tienich'
    _description = 'Tiện ích trong phòng'

    name = fields.Char(string='Tên tiện ích', required=True)
    ghichu = fields.Char(string='Ghi chú')

    _sql_constraints = [
        ('unique_ten_tienich', 'unique(name)', 'Tên tiện ích không được trùng lặp!')
    ]

    @api.constrains('name')
    def _check_unique_name_case_insensitive(self):
        for record in self:
            if record.name:
                duplicate = self.search([
                    ('id', '!=', record.id),
                    ('name', '=ilike', record.name)
                ], limit=1)
                if duplicate:
                    raise ValidationError("Tên tiện ích đã tồn tại (không phân biệt chữ hoa/thường)!")
