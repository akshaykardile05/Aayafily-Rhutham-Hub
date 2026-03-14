from django.urls import path
from . import views

urlpatterns = [
    path('', views.Home_view, name='Home'),
    path('Home1/', views.Keyboard_view, name='Home1'),
    path('HAcounstic/', views.HAcounstic, name='HAcounstic'),
    path('HPiano/', views.HPiano, name='HPiano'),
    path('HViolin/', views.HViolin, name='HViolin'),
    path('HSoundbar/', views.HSoundbar, name='HSoundbar'),
    path('HDrums/', views.drums_view, name='HDrums'),
    ########

    path('About/', views.About_view, name='About'),
    path('Profile/', views.profile_view, name='Profile'),
    path('Contact/', views.Contact_view, name='Contact'),
    path('Musical/', views.Musical_view, name='Musical'),
    path('Service/', views.Service_view, name='Service'),
    path('Shop/', views.Shop_view, name='Shop'),
    path('Privacy/', views.Privacy_Policy_view, name='Privacy'),
    path('Careers/', views.Careers_view, name='Careers'),
    path('Return/', views.Return_Policy_view, name='Return'),
    path('Shipping/', views.Shipping_Policy_view, name='Shipping'),
    path('cart/', views.cart_view, name='cart'),
    path('Add_cart/<i>/', views.add_cart_view, name='Addcart'),
    path("Product/<i>/", views.product_detail, name="ProductDetail"),
    path('Remove_cart/<i>/', views.remove_cart_view, name='Removecart'),
    path('Buy_now/<i>/', views.buy_now_view, name='Buynow'),
    path('Checkout/', views.checkout_view, name='Checkout'),
    path('Order_Success/', views.order_success, name='Order_Success'),





]


