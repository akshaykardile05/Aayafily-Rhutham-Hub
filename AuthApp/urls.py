from django.urls import path
from . import views

urlpatterns = [
    path('Login/', views.login_view, name='Login'),
    path('Register/', views.register_view, name='Register'),
    path('Logout/', views.logout_view, name='logout'),
    path('forget/', views.forget_pass, name='forget'),
    path('verify/',views.verify_password_view, name='verify'),

]
