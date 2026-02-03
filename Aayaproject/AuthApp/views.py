import random
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django .contrib.auth import authenticate,login,logout
from .forms import CustomUserCreationForm


# Create your views here.
def logout_view(request):
    logout(request)
    return redirect('Login')


def register_view(request):
    form=CustomUserCreationForm()
    if request.method == "POST":
        form=CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created, you can now login', extra_tags='success')
            return redirect("Login")
    return render(request, "AuthApp/Register.html", context={'form':form})

def login_view(request):
    if request.method == "POST":
        u=request.POST["username"]
        p=request.POST["password"]
        user=authenticate(username=u, password=p)
        if user is not None:
            if user.is_staff:
                login(request, user)
                return redirect("dashboard")
            else:
                login(request, user)
                return redirect("Home")

        else:
            messages.error(request, 'Username or password is incorrect', extra_tags='danger')
            return redirect('Login')
    return render(request, "AuthApp/Login.html", context={})

def forget_pass(request):
    if request.method == "POST":
        email=request.POST.get("email")
        otp=request.POST.get("otp")
        if email:
            user=User.objects.filter(email=email).first()
            if user:
                otp=str(random.randint(1000,9999))
                request.session['reset_otp']=otp
                request.session['reset_user_id']=user.id
                send_mail(
                    "Password Reset Request",
                    f"your OTP is {otp}",
                    'kardileakshay17@gmail.com',
                    [user.email],
                    fail_silently=False,
                )
                messages.success(request, "OTP sent successfully to your email")
                return render(request, "AuthApp/forget.html", context={'show_otp':True})
            else:
                #MESSAGE ADDED
                messages.error(request, "Email not registered")
                return redirect('Login')
        elif otp:
            if otp ==request.session['reset_otp']:
                #  MESSAGE ADDED
                messages.success(request, "OTP verified successfully")
                return redirect('verify')
            else:
                messages.error(request, "Invalid OTP")
    return render(request, "AuthApp/forget.html")


def verify_password_view(request):
    if request.method == "POST":
        password1=request.POST["password"]
        password2=request.POST["confirm_password"]
        if password1 == password2:
            uid = request.session.get('reset_user_id')
            user=User.objects.get(id=uid)
            user.set_password(password1)
            user.save()
            messages.success(request, 'Account created, you can now login', extra_tags='success')
            return redirect("Login")
    return render(request, "AuthApp/verify_password.html")

