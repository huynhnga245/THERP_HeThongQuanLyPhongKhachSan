# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class Nhanvien(models.Model):
    _inherit = 'hr.employee'

    # ================= Mã nhân viên =================
    ma_nhan_vien = fields.Char(
        string='Mã nhân viên', 
        required=True, 
        copy=False, 
        readonly=True, 
        index=True,
        default=lambda self: _('New')
    )

    # ================= Thông tin cơ bản =================
    sdt = fields.Char(string='Số điện thoại')
    email = fields.Char(string='Email')
    ngay_sinh = fields.Date(string='Ngày sinh')
    gioi_tinh = fields.Selection([
        ('nam', 'Nam'),
        ('nu', 'Nữ'),
        ('khac', 'Khác'),
    ], string='Giới tính')

    # ================= Thông tin công việc =================
    chuc_vu = fields.Many2one('hr.job', string='Chức vụ')
    trang_thai = fields.Selection([
        ('dang_lam', 'Đang làm'),
        ('thu_viec', 'Thử việc'),
        ('nghi_viec', 'Đã nghỉ'),
        ('tam_ngung', 'Tạm ngưng'),
    ], string='Trạng thái', default='dang_lam', required=True)
    lich_lam_viec = fields.Many2one('resource.calendar', string='Lịch làm việc')
    ngay_bat_dau_lam_viec = fields.Date(string='Ngày bắt đầu', default=fields.Date.today)
    ngay_ket_thuc_lam_viec = fields.Date(string='Ngày kết thúc')
    loai_nhan_vien = fields.Selection([
        ('ban_thoi_gian', 'Bán thời gian'),
        ('full_time', 'Full time'),
        ('thu_viec', 'Thử việc'),
        ('hop_dong', 'Hợp đồng'),
    ], string='Loại nhân viên', default='full_time')
    phong_ban = fields.Many2one('hr.department', string='Phòng ban')

    # ================= Field bổ sung theo XML =================
    kinh_nghiem_lam_viec = fields.Text(string='Kinh nghiệm làm việc')

    # ================= Học vấn =================
    trinh_do_chuyen_mon = fields.Selection([
        ('dai_hoc', 'Đại học'),
        ('cao_dang', 'Cao đẳng'),
        ('trung_cap', 'Trung cấp'),
        ('khac', 'Khác'),
    ], string='Trình độ chuyên môn')
    chuyen_nganh = fields.Char(string='Chuyên ngành')
    truong_tot_nghiep = fields.Char(string='Trường tốt nghiệp')
    nam_tot_nghiep = fields.Integer(string='Năm tốt nghiệp')
    chung_chi = fields.Text(string='Chứng chỉ')

    # ================= Giấy tờ =================
    cmnd_cccd = fields.Char(string='CMND/CCCD')
    ngay_cap_cmnd = fields.Date(string='Ngày cấp')
    noi_cap_cmnd = fields.Char(string='Nơi cấp')
    dia_chi_thuong_tru = fields.Text(string='Địa chỉ thường trú')
    dia_chi_tam_tru = fields.Text(string='Địa chỉ tạm trú')
    que_quan = fields.Char(string='Quê quán')
    dan_toc = fields.Char(string='Dân tộc', default='Kinh')
    ton_giao = fields.Char(string='Tôn giáo')
    tinh_trang_hon_nhan = fields.Selection([
        ('doc_than', 'Độc thân'),
        ('da_ket_hon', 'Đã kết hôn'),
        ('ly_hon', 'Ly hôn'),
    ], string='Tình trạng hôn nhân', default='doc_than')

    # ================= Liên hệ khẩn cấp =================
    nguoi_lien_he_khan_cap = fields.Char(string='Người liên hệ khẩn cấp')
    sdt_nguoi_lien_he = fields.Char(string='SĐT người liên hệ')
    moi_quan_he = fields.Char(string='Mối quan hệ')

    # ================= Lương =================
    luong_co_ban = fields.Float(string='Lương cơ bản', digits=(16, 0))
    phu_cap = fields.Float(string='Phụ cấp', digits=(16, 0))
    he_so_luong = fields.Float(string='Hệ số lương', default=1.0)
    hinh_thuc_tra_luong = fields.Selection([
        ('tien_mat', 'Tiền mặt'),
        ('chuyen_khoan', 'Chuyển khoản'),
    ], string='Hình thức trả lương', default='chuyen_khoan')
    so_tai_khoan = fields.Char(string='Số tài khoản')
    ngan_hang = fields.Char(string='Ngân hàng')

    # ================= Bảo hiểm =================
    ma_bao_hiem_xa_hoi = fields.Char(string='Mã BHXH')
    so_the_bao_hiem_y_te = fields.Char(string='Số thẻ BHYT')

    # ================= Sức khỏe =================
    trang_thai_suc_khoe = fields.Selection([
        ('tot', 'Tốt'),
        ('kha', 'Khá'),
        ('trung_binh', 'Trung bình'),
    ], string='Trạng thái sức khỏe', default='tot')
    nhom_mau = fields.Selection([
        ('A', 'A'),
        ('B', 'B'),
        ('O', 'O'),
        ('AB', 'AB'),
    ], string='Nhóm máu')

    # ================= Ghi chú =================
    ghi_chu = fields.Text(string='Ghi chú')

    # ================= Override create =================
    @api.model
    def create(self, vals):
        if vals.get('ma_nhan_vien', 'New') == 'New':
            vals['ma_nhan_vien'] = self.env['ir.sequence'].next_by_code('hr.employee.custom') or '/'
        # Đồng bộ với hr.employee
        if 'sdt' in vals:
            vals['mobile_phone'] = vals['sdt']
        if 'email' in vals:
            vals['work_email'] = vals['email']
        if 'ngay_sinh' in vals:
            vals['birthday'] = vals['ngay_sinh']
        if 'chuc_vu' in vals:
            vals['job_id'] = vals['chuc_vu']
        if 'phong_ban' in vals:
            vals['department_id'] = vals['phong_ban']
        if 'lich_lam_viec' in vals:
            vals['resource_calendar_id'] = vals['lich_lam_viec']
        return super(Nhanvien, self).create(vals)

    # ================= Override write =================
    def write(self, vals):
        # Đồng bộ với hr.employee
        if 'sdt' in vals:
            vals['mobile_phone'] = vals['sdt']
        if 'email' in vals:
            vals['work_email'] = vals['email']
        if 'ngay_sinh' in vals:
            vals['birthday'] = vals['ngay_sinh']
        if 'chuc_vu' in vals:
            vals['job_id'] = vals['chuc_vu']
        if 'phong_ban' in vals:
            vals['department_id'] = vals['phong_ban']
        if 'lich_lam_viec' in vals:
            vals['resource_calendar_id'] = vals['lich_lam_viec']
        return super(Nhanvien, self).write(vals)

    # ================= Constraints =================
    @api.constrains('sdt', 'sdt_nguoi_lien_he')
    def _check_sdt(self):
        for record in self:
            if record.sdt:
                clean_phone = record.sdt.replace('+', '').replace(' ', '').replace('-', '')
                if not clean_phone.isdigit():
                    raise ValidationError(_('Số điện thoại chỉ được chứa chữ số!'))
                if len(clean_phone) < 10 or len(clean_phone) > 12:
                    raise ValidationError(_('Số điện thoại phải có 10-12 chữ số!'))

    @api.constrains('email')
    def _check_email(self):
        for record in self:
            if record.email and '@' not in record.email:
                raise ValidationError(_('Email không hợp lệ!'))

    @api.constrains('cmnd_cccd')
    def _check_cmnd(self):
        for record in self:
            if record.cmnd_cccd:
                if not record.cmnd_cccd.isdigit():
                    raise ValidationError(_('CMND/CCCD chỉ được chứa chữ số!'))
                if len(record.cmnd_cccd) not in [9, 12]:
                    raise ValidationError(_('CMND phải có 9 số hoặc CCCD phải có 12 số!'))
