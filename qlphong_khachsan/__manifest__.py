{
    'name': 'Quản Lý Phòng Khách Sạn',
    'version': '1.0',
    'category': 'Quản lý khách sạn',
    'summary': 'Quản lý phòng khách sạn',
    'description': 'Quản lý phòng (đơn, đôi, VIP), tiện ích (tủ lạnh, ti vi, máy giặt…), trạng thái, giá, lịch sử sử dụng.',
    'author': 'Nhom 4',
    'depends': ['base'],
    'data': [
        'data/sequence_data.xml',
        'views/tienich_views.xml',
        'views/phong_views.xml',
        'views/menu.xml',
        'security/ir.model.access.csv',  
    ],
    'installable': True,
    'application': True,
}
