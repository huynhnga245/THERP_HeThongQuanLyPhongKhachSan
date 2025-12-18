{
    'name': 'Quản Lý Đặt Phòng Khách Sạn',
    'version': '1.0',
    'category': 'Quản lý đặt phòng',
    'summary': 'Đặt nhiều phòng cùng lúc, tự động tính tiền, kiểm tra phòng trống',
    'description': """
Module quản lý đặt phòng khách sạn:
- Đặt nhiều phòng cùng lúc
- Tự động tính tổng tiền theo số đêm x giá phòng
- Kiểm tra phòng trống trong thời gian đặt
- Cập nhật trạng thái phòng khi nhận / trả
- Tạo hóa đơn thanh toán
""",
    'author': 'Nhóm 4',
    'depends': ['base', 'qlphong_khachsan'],

    # ✅ ĐÚNG VỊ TRÍ
    'assets': {
        'web.assets_backend': [
            'qldatphong_ksan/static/src/css/kanban.css',
        ],
    },

    'data': [
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/dichvu_views.xml',
        'views/datphong_views.xml',
        'views/menu.xml',
    ],

    'installable': True,
    'application': True,
}
