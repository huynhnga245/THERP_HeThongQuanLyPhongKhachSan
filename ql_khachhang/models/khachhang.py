# -*- coding: utf-8 -*-
from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'

    # ==================== THÔNG TIN CƠ BẢN ====================
    ma_khachhang = fields.Char(string='Mã Khách Hàng', readonly=True, copy=False, default='New')
    cmnd_cccd = fields.Char(string='CMND/CCCD')
    ngay_sinh = fields.Date(string='Ngày Sinh')
    gioi_tinh = fields.Selection([
        ('nam', 'Nam'),
        ('nu', 'Nữ'),
        ('khac', 'Khác')
    ], string='Giới Tính')
    quoc_tich = fields.Many2one('res.country', string='Quốc Tịch')
    nghe_nghiep = fields.Char(string='Nghề Nghiệp')
    dia_chi_thuong_tru = fields.Text(string='Địa Chỉ Thường Trú')

    # ==================== LIÊN HỆ KHẨN ====================
    nguoi_lien_he_khan = fields.Char(string='Người Liên Hệ Khẩn Cấp')
    sdt_lien_he_khan = fields.Char(string='SĐT Liên Hệ Khẩn')

    # ==================== TIỀN TỆ ====================
    company_currency_id = fields.Many2one(
        'res.currency', string='Tiền Tệ',
        default=lambda self: self.env.company.currency_id.id
    )

    # ==================== LỊCH SỬ ĐẶT PHÒNG ====================
    so_lan_dat_phong = fields.Integer(string='Số Lần Đặt Phòng', default=0)
    lan_dat_phong_dau = fields.Date(string='Lần Đặt Đầu')
    lan_dat_phong_cuoi = fields.Date(string='Lần Đặt Cuối')
    tong_so_dem = fields.Integer(string='Tổng Số Đêm', default=0)
    so_dem_trung_binh = fields.Float(string='Số Đêm TB', digits=(12, 1))

    # ==================== PHÂN LOẠI ====================
    customer_type = fields.Selection([
        ('moi', 'Khách Mới'),
        ('thuong', 'Khách Thường'),
        ('vip', 'Khách VIP'),
        ('kim_cuong', 'Khách Kim Cương')
    ], string='Loại Khách Hàng', compute='_compute_customer_type', store=True)

    # ==================== HÀNH VI & SỞ THÍCH ====================
    loai_phong_yeu_thich = fields.Char(string='Loại Phòng Yêu Thích')
    dich_vu_them_yeu_thich = fields.Char(string='Dịch Vụ Ưa Thích')
    mua_dat_phong_ua_thich = fields.Char(string="Mua Đặt Phòng Ưa Thích")
    hinh_thuc_dat_phong = fields.Selection([
        ('online', 'Đặt Online'),
        ('phone', 'Đặt Qua Điện Thoại'),
        ('truc_tiep', 'Đặt Trực Tiếp'),
        ('dai_ly', 'Qua Đại Lý')
    ], string='Hình Thức Đặt')
    thoi_gian_dat_trung_binh = fields.Integer(string='TG Đặt Trước (Ngày)')
    ty_le_huy_phong = fields.Float(string='Tỷ Lệ Hủy (%)')

    # ==================== ĐÁNH GIÁ & KHIẾU NẠI ====================
    muc_do_hai_long = fields.Selection([
        ('1', '⭐ Rất Không Hài Lòng'),
        ('2', '⭐⭐ Không Hài Lòng'),
        ('3', '⭐⭐⭐ Trung Bình'),
        ('4', '⭐⭐⭐⭐ Hài Lòng'),
        ('5', '⭐⭐⭐⭐⭐ Rất Hài Lòng')
    ], string='Mức Độ Hài Lòng', default='4')
    so_lan_khieu_nai = fields.Integer(string='Số Lần Khiếu Nại', default=0)
    ghi_chu_khieu_nai = fields.Text(string='Ghi Chú Khiếu Nại')

    # ==================== TRẠNG THÁI ====================
    so_ngay_khong_su_dung = fields.Integer(string='Số Ngày Không SD', default=0)
    tinh_trang_hoat_dong = fields.Selection([
        ('active', 'Đang Hoạt Động'),
        ('inactive', 'Không Hoạt Động'),
        ('at_risk', 'Nguy Cơ Rời Đi')
    ], string='Trạng Thái KH', default='active')

    # ==================== QUẢN LÝ ====================
    nhan_vien_phu_trach = fields.Many2one('res.users', string='Nhân Viên Phụ Trách')
    ghi_chu_noi_bo = fields.Text(string='Ghi Chú Nội Bộ')
    uu_dai_dac_biet = fields.Text(string='Ưu Đãi Đặc Biệt')

    # ==================== CÁC FIELD MỚI ====================
    so_thich_do_an = fields.Char(string="Sở Thích Đồ Ăn")
    so_thich_do_uong = fields.Char(string="Sở Thích Đồ Uống")
    so_thich_dich_vu_spa = fields.Boolean(string="Thích Spa?")
    so_thich_du_lich = fields.Char(string="Loại Hình Du Lịch Ưa Thích")
    thoi_quen_checkin = fields.Char(string="Thói Quen Check-in")
    thoi_quen_checkout = fields.Char(string="Thói Quen Check-out")
    uu_tien_gia_ca = fields.Integer(string="Ưu Tiên Giá Cả (1-10)")
    uu_tien_chat_luong = fields.Integer(string="Ưu Tiên Chất Lượng (1-10)")
    uu_tien_tien_nghi = fields.Integer(string="Ưu Tiên Tiện Nghi (1-10)")
    tong_tien_dich_vu = fields.Monetary(string="Tổng Chi Dịch Vụ", currency_field="company_currency_id")
    tong_tien_do_an = fields.Monetary(string="Tổng Chi Ăn Uống", currency_field="company_currency_id")
    tong_tien_giat_ui = fields.Monetary(string="Tổng Tiền Giặt Ủi", currency_field="company_currency_id")
    tong_tien_spa = fields.Monetary(string="Tổng Chi Spa", currency_field="company_currency_id")
    zalo = fields.Char(string="Zalo")
    facebook = fields.Char(string="Facebook")
    instagram = fields.Char(string="Instagram")
    thoi_gian_luu_tru_ua_thich = fields.Selection([
        ('ngan', 'Dưới 2 ngày'),
        ('vua', '2–5 ngày'),
        ('dai', 'Trên 5 ngày')
    ], string="Thời Gian Lưu Trú Thường Gặp")
    nhom_khach = fields.Selection([
        ('ca_nhan', 'Cá Nhân'),
        ('gia_dinh', 'Gia Đình'),
        ('cong_ty', 'Công Ty'),
        ('doan', 'Theo Đoàn')
    ], string='Nhóm Khách')
    ghi_chu_so_thich = fields.Text(string="Ghi Chú Sở Thích")
    ghi_chu_hanh_vi = fields.Text(string="Ghi Chú Hành Vi")
    ghi_chu_tai_chinh = fields.Text(string="Ghi Chú Tài Chính")
    diem_trung_thanh = fields.Float(string="Điểm Trung Thành")
    diem_rui_ro = fields.Float(string="Điểm Rủi Ro Rời Đi")
    diem_tiem_nang = fields.Float(string="Điểm Tiềm Năng MUA THÊM")
    tan_suat_quay_lai = fields.Integer(string="Tần Suất Quay Lại/Năm")
    uu_tien_hoa_don = fields.Boolean(string="Thanh Toán Nhanh")
    uu_tien_phong_view_dep = fields.Boolean(string="Thích Phòng View Đẹp")

    # ==================== LIÊN KẾT PHIẾU ĐẶT PHÒNG ====================
    datphong_ids = fields.Many2many(
    'khachsan.datphong',
    'datphong_khachhang_rel',  # tên bảng trung gian
    'partner_id',              # cột res.partner_id
    'datphong_id',             # cột khachsan.datphong_id
    string='Phiếu Đặt Phòng'
)


    # ==================== TẠO MÃ KHÁCH HÀNG ====================
    @api.model
    def create(self, vals):
        if vals.get('ma_khachhang', 'New') == 'New':
            seq = self.env['ir.sequence'].next_by_code('res.partner.khachhang')
            vals['ma_khachhang'] = seq or 'KH' + str(self.env['res.partner'].search_count([]) + 1).zfill(5)
        return super().create(vals)

    # ==================== COMPUTE CHI TIÊU ====================
    total_spent = fields.Monetary(
        string='Tổng Chi Tiêu',
        compute='_compute_spending_stats',
        store=False,
        currency_field='company_currency_id'
    )
    chi_tieu_trung_binh = fields.Monetary(
        string='Chi Tiêu TB',
        compute='_compute_spending_stats',
        store=False,
        currency_field='company_currency_id'
    )
    chi_tieu_cao_nhat = fields.Monetary(
        string='Chi Tiêu Cao Nhất',
        compute='_compute_spending_stats',
        store=False,
        currency_field='company_currency_id'
    )
    chi_tieu_thap_nhat = fields.Monetary(
        string='Chi Tiêu Thấp Nhất',
        compute='_compute_spending_stats',
        store=False,
        currency_field='company_currency_id'
    )

    
    @api.depends('datphong_ids.tong_tien', 'datphong_ids.trang_thai')
    def _compute_spending_stats(self):
        for partner in self:
        # Lọc các phiếu đặt phòng đã hoàn tất
            done_amounts = [dp.tong_tien or 0.0 for dp in partner.datphong_ids if dp.trang_thai == 'done']
        
            total = sum(done_amounts)
            partner.total_spent = total
            partner.chi_tieu_cao_nhat = max(done_amounts) if done_amounts else 0.0
            partner.chi_tieu_thap_nhat = min(done_amounts) if done_amounts else 0.0
            partner.chi_tieu_trung_binh = total / len(done_amounts) if done_amounts else 0.0

    @api.depends('total_spent')
    def _compute_customer_type(self):
       for partner in self:
            if partner.total_spent >= 10000000:
               partner.customer_type = 'kim_cuong'
            elif partner.total_spent >= 5000000:
               partner.customer_type = 'vip'
            elif partner.total_spent >= 2000000:
               partner.customer_type = 'thuong'
            else:
               partner.customer_type = 'moi'
    
    def _compute_total_spent(self):
        for partner in self:
            done_amounts = [dp.tong_tien or 0.0 for dp in partner.datphong_ids if dp.trang_thai == 'done']
            total = sum(done_amounts)
            partner.total_spent = total
            partner.chi_tieu_cao_nhat = max(done_amounts) if done_amounts else 0.0
            partner.chi_tieu_thap_nhat = min(done_amounts) if done_amounts else 0.0
            partner.chi_tieu_trung_binh = total / len(done_amounts) if done_amounts else 0.0

