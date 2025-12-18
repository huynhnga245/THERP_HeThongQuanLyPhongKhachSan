from odoo import models, fields, api

class DichVu(models.Model):
    _name = "khachsan.dichvu"
    _rec_name = "ten_dichvu"
    _description = "Danh mục dịch vụ khách sạn"

    ma_dichvu = fields.Char(string="Mã dịch vụ", copy=False, readonly=True, default="Mới")
    ten_dichvu = fields.Char(string="Tên dịch vụ", required=True)
    gia = fields.Float(string="Giá (VNĐ)", required=True)
    don_vi_tinh = fields.Char(string="Đơn vị tính", default="lần")
    mo_ta = fields.Text(string="Mô tả")

    def name_get(self):
        result = []
        for record in self:
            # Hiển thị cả mã và tên dịch vụ 
            name = f"[{record.ma_dichvu}] {record.name}" if record.ma_dichvu else record.name
            result.append((record.id, name))
        return result

    @staticmethod
    def _generate_code(last_code):
        number = 1
        if last_code and len(last_code) > 2 and last_code[2:].isdigit():
            number = int(last_code[2:]) + 1
        return f"DV{number:04d}"

    @api.model
    def create(self, vals):
        if vals.get("ma_dichvu", "Mới") == "Mới":
            last = self.search([], order="id desc", limit=1)
            vals["ma_dichvu"] = self._generate_code(last.ma_dichvu if last else None)
        return super(DichVu, self).create(vals)
