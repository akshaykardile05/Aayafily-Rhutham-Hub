from django.urls import path
from .import views

urlpatterns =[
    path('dashborad/', views.dashboard_view, name='dashboard'),
    path('manage_products/', views.manage_products_view, name='Manage'),
    path('Customer/', views.customer_view, name='Customer'),
    path('Products/', views.product_view, name='Product'),
    path('Add_product/', views.add_product_view, name='Add'),
    path('Update/<i>/', views.update_product_view),
    path('Delete/<i>/', views.delete_product_view, name='Delete'),
    path('Customer_orders/', views.customer_orders_view, name='Customer_orders'),
    path('Staff/Orders/',views.staff_orders_view, name='StaffOrders'),
 ]