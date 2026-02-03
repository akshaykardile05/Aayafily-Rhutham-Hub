from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .forms import MusicalForm
from .models import MusicalModel
from django.contrib.auth.decorators import login_required, user_passes_test
from AayaApp.models import OrderModel


def staff_check(user):
    return user.is_staff
# Create your views here.


@login_required
@user_passes_test(staff_check, login_url='Login')
def dashboard_view(request):

    total_customers = User.objects.filter( is_staff=False,is_superuser=False).count()

    total_products = MusicalModel.objects.count()

    customer_orders = OrderModel.objects.filter(user__is_staff=False).count()
    staff_orders = OrderModel.objects.count()

    context = {"total_customers": total_customers,"total_products": total_products,'customer_orders': customer_orders,'staff_orders': staff_orders}
    return render(request, "StaffApp/staff_dashboard.html", context)

@user_passes_test(staff_check, login_url='Login')
def manage_products_view(request):
    products = MusicalModel.objects.all()
    context = {'products': products}
    return render(request, 'StaffApp/manage_products.html',context)


@user_passes_test(staff_check, login_url='Login')
@login_required
def product_view(request):
        total_products = MusicalModel.objects.count()
        products = MusicalModel.objects.all()
        return render( request,"StaffApp/Product.html",
                       {"total_products": total_products,"products": products})



@user_passes_test(staff_check, login_url='Login')
def customer_view(request):
        customers = User.objects.filter(is_staff=False,is_superuser=False)
        return render(request, "StaffApp/Customer.html", {"customers": customers})


@user_passes_test(staff_check, login_url='Login')
def add_product_view(request):
    form=MusicalForm()
    if request.method=='POST':
        form=MusicalForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('Manage')
    return render(request, 'StaffApp/Add_product.html',context={'form':form})


def delete_product_view(request,i):
    M_obj = MusicalModel.objects.get(id=i)
    M_obj.delete()
    return redirect('Manage')

def update_product_view(request,i):
    s_obj = MusicalModel.objects.get(id=i)
    form=MusicalForm(instance=s_obj)
    if request.method == "POST":
        form=MusicalForm(request.POST,instance=s_obj)
        if form.is_valid():
            form.save()
            return redirect('Manage')
    return render(request, 'StaffApp/Add_product.html',context={'form':form})

@login_required
def customer_orders_view(request):
    orders = OrderModel.objects.filter(
        user__is_staff=False).select_related('user', 'product').order_by('-order_date')
    total_orders = orders.count()
    context = {'orders': orders,'total_orders': total_orders}
    return render(request, 'StaffApp/Customer_orders.html', {'orders': orders})

@login_required
@user_passes_test(lambda u: u.is_staff)
def staff_orders_view(request):
    orders = OrderModel.objects.all().order_by('-order_date')
    return render(request, 'StaffApp/staff_orders.html', {'orders': orders})
