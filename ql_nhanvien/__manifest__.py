# -*- coding: utf-8 -*-
{
    'name': 'Quản lý nhân viên',
    'version': '1.0',
    'summary': 'Mở rộng quản lý nhân viên với 40+ trường thông tin',
    'description': '''
        Module quản lý nhân viên nâng cao
        =====================================
        - Tự động tạo mã nhân viên (NV0001, NV0002...)
        - Quản lý trạng thái nhân viên (đang làm, thử việc, nghỉ việc...)
        - Quản lý thông tin cá nhân chi tiết
        - Quản lý học vấn và chuyên môn
        - Quản lý lương và phúc lợi
        - Quản lý bảo hiểm
        - Validation dữ liệu đầu vào
        - Menu riêng cho quản lý nhân viên
    ''',
    'author': 'Nhóm 4',
    'website': '',
    'category': 'Human Resources',
    'depends': ['hr', 'resource'],
    'data': [
        'security/ir.model.access.csv',
        'data/sequence_hr_employee.xml',
        'views/nhanvien_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}