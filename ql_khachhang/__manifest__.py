{
    'name': 'Quản lý khách hàng',
    'version': '1.0',
    'category': 'Sales',
    'author': 'Nhóm 4',
    'summary': 'Phân loại khách hàng dựa trên phiếu đặt phòng',
    'license': 'LGPL-3',

    # Vẫn giữ nguyên như module cũ
    'depends': ['base', 'qldatphong_ksan', 'contacts', 'mail'],

    'data': [
        'security/ir.model.access.csv',

        # Thêm sequence để tạo mã KH tự động
        'data/sequence.xml',

        # View của bạn
        'views/khachhang_views.xml',
        'views/menu.xml',
    ],

    'installable': True,
    'application': True,
}
