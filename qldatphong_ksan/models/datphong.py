from odoo import models, fields, api
from odoo.exceptions import UserError, ValidationError


class KhachSanDatPhong(models.Model):
    _name = "khachsan.datphong"
    _description = "Đặt phòng khách sạn"

    # ==========================
    # THÔNG TIN CƠ BẢN
    # ==========================
    ma_phieu = fields.Char(
        string="Mã phiếu",
        required=True,
        copy=False,
        readonly=True,
        default="Mới"
    )
    khach_hang_ids = fields.Many2many(
    'res.partner',
    'datphong_khachhang_rel',  # tên bảng trung gian trùng nhau
    'datphong_id',             # cột khachsan.datphong_id
    'partner_id',              # cột res.partner_id
    string="Khách hàng"
)
    khach_hang_info = fields.Text(string="Thông tin khách hàng", compute="_compute_khach_hang_info")
    
    ngay_den = fields.Date(string="Ngày đến", required=True, default=fields.Date.today)
    ngay_di = fields.Date(string="Ngày đi", required=True)
    so_dem = fields.Integer(string="Số đêm", compute="_compute_so_dem", store=True)
    
    phong_ids = fields.Many2many(
        'khachsan.phong', string="Phòng đặt"
    )
    phong_info = fields.Text(string="Thông tin phòng", compute="_compute_phong_info")
    
    dichvu_line_ids = fields.One2many('khachsan.datphong.line', 'datphong_id', string="Dịch vụ")

    tong_tien = fields.Monetary(string="Tổng tiền", compute="_compute_tong_tien", store=True)
    currency_id = fields.Many2one('res.currency', string="Tiền tệ", default=lambda self: self.env.company.currency_id.id)
    currency_name = fields.Char(string="Tên tiền tệ", compute="_compute_currency_name")

    trang_thai = fields.Selection([
        ('draft', 'Mới tạo'),
        ('booked', 'Đã tạo phiếu'),
        ('confirm', 'Đã xác nhận'),
        ('received', 'Đã nhận phòng'),
        ('done', 'Đã trả phòng'),
        ('cancel', 'Đã hủy'),
    ], string="Trạng thái", default='draft', tracking=True)

    # ==========================
    # SQL Constraint
    # ==========================
    _sql_constraints = [
        ('unique_ma_phieu', 'unique(ma_phieu)', 'Mã phiếu đã tồn tại!'),
    ]

    def _update_total_spent(self):
        for rec in self:
            for kh in rec.khach_hang_ids:
            # Tính tổng tất cả phiếu đặt phòng đã hoàn tất của khách
                total = sum(
                    dp.tong_tien for dp in self.env['khachsan.datphong'].search([
                    ('khach_hang_ids', 'in', kh.id),
                    ('trang_thai', '=', 'done')
                ])
            )
                kh.total_spent = total


    # ==========================
# RÀNG BUỘC BẮT BUỘC
# ==========================
    @api.constrains('khach_hang_ids', 'phong_ids', 'ngay_den', 'ngay_di')
    def _check_required_fields(self):
        for rec in self:
        # Khách hàng bắt buộc
            if not rec.khach_hang_ids:
               raise ValidationError("Bạn phải chọn ít nhất một khách hàng!")

        # Phòng bắt buộc
            if not rec.phong_ids:
               raise ValidationError("Bạn phải chọn ít nhất một phòng!")

        # Ngày đi > Ngày đến
            if rec.ngay_den and rec.ngay_di and rec.ngay_di <= rec.ngay_den:
               raise ValidationError("Ngày đi phải lớn hơn ngày đến!")


    # ==========================
    # COMPUTE SỐ ĐÊM
    # ==========================
    @api.depends('ngay_den', 'ngay_di')
    def _compute_so_dem(self):
        for rec in self:
            if rec.ngay_den and rec.ngay_di:
                rec.so_dem = max((rec.ngay_di - rec.ngay_den).days, 1)
            else:
                rec.so_dem = 1

    # ==========================
    # COMPUTE THÔNG TIN KHÁCH HÀNG
    # ==========================
    @api.depends('khach_hang_ids')
    def _compute_khach_hang_info(self):
        for rec in self:
            if rec.khach_hang_ids:
                lines = [f"Tên: {kh.name or ''} | ĐT: {kh.phone or ''}" for kh in rec.khach_hang_ids]
                rec.khach_hang_info = "\n".join(lines)
            else:
                rec.khach_hang_info = ''

    # ==========================
    # COMPUTE THÔNG TIN PHÒNG
    # ==========================
    @api.depends('phong_ids')
    def _compute_phong_info(self):
        for rec in self:
            if rec.phong_ids:
                details = []
                for p in rec.phong_ids:
                    loai_phong_label = dict(p._fields['loai_phong'].selection).get(p.loai_phong, '')
                    loai_giuong_label = dict(p._fields['loai_giuong'].selection).get(p.loai_giuong, '')
                    details.append(
                        f"Mã phòng: {p.ma_phong or ''} | "
                        f"Tên: {p.ten_phong or ''} | "
                        f"Loại: {loai_phong_label} | "
                        f"Giường: {loai_giuong_label} | "
                        f"Tối đa: {p.so_nguoi_toi_da or ''} người | "
                        f"Giá: {p.gia or 0}"
                    )
                rec.phong_info = "\n".join(details)
            else:
                rec.phong_info = ""

    # ==========================
    # COMPUTE TỔNG TIỀN
    # ==========================
    @api.depends('phong_ids', 'phong_ids.gia', 'so_dem', 'dichvu_line_ids.tong_tien')
    def _compute_tong_tien(self):
        for rec in self:
            tong_phong = sum(p.gia for p in rec.phong_ids) * (rec.so_dem or 1)
            tong_dv = sum(line.tong_tien for line in rec.dichvu_line_ids)
            rec.tong_tien = tong_phong + tong_dv
    # ==========================
    # COMPUTE TÊN TIỀN TỆ
    # ==========================
    @api.depends('currency_id')
    def _compute_currency_name(self):
        for rec in self:
            rec.currency_name = rec.currency_id.display_name if rec.currency_id else ""

    # ==========================
    # DYNAMIC DOMAIN PHÒNG THEO NGÀY
    # ==========================
    @api.onchange('ngay_den', 'ngay_di')
    def _onchange_ngay(self):
        if not self.ngay_den or not self.ngay_di:
            return {'domain': {'phong_ids': [('trang_thai', '=', 'trong')]}}

        overlapping_reservations = self.env['khachsan.datphong'].search([
            ('id', '!=', self.id),
            ('trang_thai', 'not in', ['cancel']),
            ('ngay_den', '<', self.ngay_di),
            ('ngay_di', '>', self.ngay_den),
        ])
        phong_da_dat = overlapping_reservations.mapped('phong_ids').ids

        domain = [
            '|',
            ('trang_thai', '=', 'trong'),
            ('id', 'in', self.phong_ids.ids),
            ('id', 'not in', phong_da_dat),
        ]
        return {'domain': {'phong_ids': domain}}

    # ==========================
    # KIỂM TRA PHÒNG TRÙNG
    # ==========================
    @api.constrains('phong_ids', 'ngay_den', 'ngay_di')
    def _check_phong_trung(self):
        for rec in self:
            if not rec.phong_ids or not rec.ngay_den or not rec.ngay_di:
                continue

            overlapping = self.search([
                ('id', '!=', rec.id),
                ('trang_thai', 'not in', ['cancel']),
                ('phong_ids', 'in', rec.phong_ids.ids),
                ('ngay_den', '<=', rec.ngay_di),
                ('ngay_di', '>=', rec.ngay_den),
            ])
            if overlapping:
                phong_trung = ", ".join(rec.phong_ids.mapped('ten_phong'))
                raise ValidationError(f"Phòng {phong_trung} đã được đặt trong khoảng thời gian này!")

    # ==========================
    # TẠO MÃ PHIẾU TỰ ĐỘNG
    # ==========================
    @api.model
    def create(self, vals):
        if vals.get('ma_phieu', 'Mới') == 'Mới':
            existing_codes = self.search([]).mapped('ma_phieu')
            existing_numbers = sorted([
                int(''.join(filter(str.isdigit, code)))
                for code in existing_codes
                if ''.join(filter(str.isdigit, code)).isdigit()
            ])
            next_number = 1
            for num in existing_numbers:
                if num == next_number:
                    next_number += 1
                else:
                    break
            vals['ma_phieu'] = f'DP{next_number:04d}'
        return super().create(vals)

    def write(self, vals):
        if 'ma_phieu' in vals:
            raise UserError("Không được phép thay đổi mã phiếu sau khi đã tạo.")
        return super().write(vals)

    # ==========================
    # ACTIONS
    # ==========================
    def action_tao_phieu(self):
        for rec in self:
            if rec.trang_thai != 'draft':
                raise UserError("Chỉ có thể tạo phiếu khi trạng thái là Mới tạo")
            if not rec.phong_ids:
                raise UserError("Bạn chưa chọn phòng")
            rec.phong_ids.write({'trang_thai': 'dat'})
            rec.trang_thai = 'booked'

    def action_xac_nhan(self):
        for rec in self:
            if rec.trang_thai != 'booked':
                raise UserError("Chỉ xác nhận khi đã tạo phiếu")
            rec.trang_thai = 'confirm'
            if rec.phong_ids:
                rec.phong_ids.write({'trang_thai': 'dat'})

    def action_nhan_phong(self):
        for rec in self:
            if rec.trang_thai != 'confirm':
                raise UserError("Chỉ nhận phòng khi đã xác nhận")
            rec.trang_thai = 'received'

    def action_tra_phong(self):
        for rec in self:
            if rec.trang_thai != 'received':
               raise UserError("Phải ở trạng thái nhận phòng")
            rec.phong_ids.write({'trang_thai': 'trong'})
            rec.trang_thai = 'done'
            for kh in rec.khach_hang_ids:
                kh._compute_total_spent()


    def action_huy(self):
        for rec in self:
            if rec.trang_thai in ['done', 'cancel']:
                raise UserError("Không thể hủy khi đã hoàn tất hoặc hủy")
            rec.phong_ids.write({'trang_thai': 'trong'})
            rec.trang_thai = 'cancel'


# ==========================
# CHI TIẾT DỊCH VỤ
# ==========================
class KhachSanDatPhongLine(models.Model):
    _name = "khachsan.datphong.line"
    _description = "Chi tiết dịch vụ đặt phòng"

    datphong_id = fields.Many2one('khachsan.datphong', ondelete='cascade')
    dichvu_id = fields.Many2one('khachsan.dichvu', string="Dịch vụ")
    ten_dichvu = fields.Char(string="Tên dịch vụ", compute="_compute_ten_dichvu", store=True)
    so_luong = fields.Integer(default=1)
    gia = fields.Float(related='dichvu_id.gia', store=True)
    tong_tien = fields.Float(compute='_compute_tong_tien', store=True)

    @api.depends('dichvu_id')
    def _compute_ten_dichvu(self):
        for line in self:
            line.ten_dichvu = line.dichvu_id.ten_dichvu if line.dichvu_id else ""

    @api.depends('so_luong', 'gia')
    def _compute_tong_tien(self):
        for line in self:
            line.tong_tien = line.so_luong * (line.gia or 0)
