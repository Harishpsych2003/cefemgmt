from django.urls import path
from . import views

urlpatterns = [
    # Pages
    path('', views.dashboard, name='dashboard'),
    path('menu/', views.menu_management, name='menu_management'),
    path('orders/', views.order_management, name='order_management'),
    path('billing/', views.billing, name='billing'),
    path('billing/<int:order_id>/', views.billing, name='billing_detail'),
    path('search/', views.search, name='search'),
    
    # API Endpoints
    path('api/menu-items/', views.api_get_menu_items, name='api_get_menu_items'),
    path('api/menu-items/add/', views.api_add_menu_item, name='api_add_menu_item'),
    path('api/menu-items/<int:item_id>/update/', views.api_update_menu_item, name='api_update_menu_item'),
    path('api/menu-items/<int:item_id>/delete/', views.api_delete_menu_item, name='api_delete_menu_item'),
    
    path('api/orders/', views.api_get_orders, name='api_get_orders'),
    path('api/orders/create/', views.api_create_order, name='api_create_order'),
    
    path('api/stats/', views.api_get_stats, name='api_get_stats'),
]
