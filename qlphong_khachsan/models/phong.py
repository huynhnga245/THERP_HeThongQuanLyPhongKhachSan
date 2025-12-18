from odoo import models, fields, api
from odoo.exceptions import UserError
import base64
from odoo.modules.module import get_module_resource


class HotelPhong(models.Model):
    _name = "khachsan.phong"
    _description = "Phòng khách sạn"
    _order = "ma_phong asc"

    # ==========================
    # THÔNG TIN CƠ BẢN
    # ==========================
    ma_phong = fields.Char(
        string="Mã phòng",
        required=True,
        readonly=True,
        copy=False,
        default='Mới'
    )
    ten_phong = fields.Char(string="Tên phòng", required=True)
    loai_phong = fields.Selection([
        ('don', 'Phòng đơn'),
        ('doi', 'Phòng đôi'),
        ('vip', 'Phòng VIP'),
    ], string="Loại phòng", required=True)
    gia = fields.Float(string="Giá / đêm (VNĐ)", required=True)
    trang_thai = fields.Selection([
        ('trong', 'Trống'),
        ('dat', 'Đã đặt'),
        ('dondep', 'Đang dọn dẹp'),
    ], string="Trạng thái", default='trong')
    mo_ta = fields.Text(string="Mô tả")

    # ==========================
    # CHI TIẾT PHÒNG
    # ==========================
    so_giuong = fields.Integer(string="Số giường", default=1)
    loai_giuong = fields.Selection([
        ('don', 'Giường đơn'),
        ('doi', 'Giường đôi'),
        ('king', 'King'),
        ('queen', 'Queen'),
    ], string="Loại giường")
    so_nguoi_toi_da = fields.Integer(string="Số người tối đa", default=1)
    ngay_tao = fields.Datetime(string="Ngày tạo", default=fields.Datetime.now)
    tienich_ids = fields.Many2many('khachsan.tienich', string="Tiện Ích")

    # ==========================
    # HÌNH ẢNH
    # ==========================
    image_1920 = fields.Image(
        string="Ảnh phòng",
        max_width=1920,
        max_height=1920,
        help="Ảnh đại diện của phòng khách sạn.",
        default=lambda self: self._get_default_image()
    )

    # ==========================
    # RÀNG BUỘC DỮ LIỆU
    # ==========================
    _sql_constraints = [
        ('unique_ma_phong', 'unique(ma_phong)', 'Mã phòng đã tồn tại!'),
        ('unique_ten_phong', 'unique(ten_phong)', 'Tên phòng đã tồn tại!'),
    ]

    # ==========================
    # ẢNH MẶC ĐỊNH
    # ==========================
    @api.model
    def _get_default_image(self):
        path = get_module_resource('phong_ksan', 'static/img', 'phong_default.png')
        if path:
            with open(path, 'rb') as f:
                return base64.b64encode(f.read())
        return False

    # ==========================
    # TẠO MÃ PHÒNG TỰ ĐỘNG (CÓ TÁI SỬ DỤNG)
    # ==========================
    @api.model
    def create(self, vals):
        if vals.get('ma_phong', 'Mới') == 'Mới':
            # Lấy tất cả mã hiện có
            existing_codes = self.search([]).mapped('ma_phong')
            existing_numbers = sorted([
                int(''.join(filter(str.isdigit, code)))
                for code in existing_codes
                if ''.join(filter(str.isdigit, code)).isdigit()
            ])

            # Tìm số nhỏ nhất bị thiếu
            next_number = 1
            for num in existing_numbers:
                if num == next_number:
                    next_number += 1
                else:
                    break

            vals['ma_phong'] = f'P{next_number:04d}'

        return super(HotelPhong, self).create(vals)

    # ==========================
    # KHÓA KHÔNG CHO SỬA MÃ PHÒNG
    # ==========================
    def write(self, vals):
        if 'ma_phong' in vals:
            raise UserError("Không được phép thay đổi mã phòng sau khi đã tạo.")
        return super(HotelPhong, self).write(vals)

    # ==========================
    # THỐNG KÊ TRẠNG THÁI (CHO KANBAN)
    # ==========================
    count_trong = fields.Integer(string="Phòng trống", compute="_compute_count_trang_thai", store=False)
    count_dondep = fields.Integer(string="Phòng đang dọn", compute="_compute_count_trang_thai", store=False)
    count_dat = fields.Integer(string="Phòng đã đặt", compute="_compute_count_trang_thai", store=False)

    @api.depends()
    def _compute_count_trang_thai(self):
        """Tính tổng số lượng phòng theo trạng thái (toàn hệ thống)."""
        counts = {
            'trong': self.env['khachsan.phong'].search_count([('trang_thai', '=', 'trong')]),
            'dondep': self.env['khachsan.phong'].search_count([('trang_thai', '=', 'dondep')]),
            'dat': self.env['khachsan.phong'].search_count([('trang_thai', '=', 'dat')]),
        }
        for rec in self:
            rec.count_trong = counts['trong']
            rec.count_dondep = counts['dondep']
            rec.count_dat = counts['dat']
