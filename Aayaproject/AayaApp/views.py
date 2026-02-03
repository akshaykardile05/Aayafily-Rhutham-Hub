from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from StaffApp.models import MusicalModel
from .models import CartModel
from .models import OrderModel
import razorpay
from django.conf import settings

# Create your views here.
def Home_view(request):

    return render(request, 'AayaApp/Home.html')
def Keyboard_view(request):
    products = MusicalModel.objects.filter(Category='Keyboard')
    return render(request, 'AayaApp/Keyboard.html',context={'products':products})
def HAcounstic(request):
    products = MusicalModel.objects.filter(Category='Guitar')
    return render(request, 'AayaApp/HAcoustic.html',context={'products':products})
def HPiano(request):
    products = MusicalModel.objects.filter(Category='Piano')
    return render(request, 'AayaApp/HPiano.html',context={'products':products})
def HViolin(request):
    products = MusicalModel.objects.filter(Category='Violin')
    return render(request, 'AayaApp/HViolin.html',context={'products':products})
def HSoundbar(request):
    products = MusicalModel.objects.filter(Category='Soundbar')
    return render(request, 'AayaApp/HSoundbar.html',context={'products':products})
def drums_view(request):
    products = MusicalModel.objects.filter(Category='Drums')
    return render(request, 'AayaApp/Drums.html',context={'products':products})


@login_required
def profile_view(request):
    return render(request, 'AayaApp/Profile.html')

def About_view(request):
    return render(request, 'AayaApp/About.html',context={})

def Contact_view(request):
    show_popup = False   # ✅ default False

    if request.method == 'POST':
        email = request.POST.get('email')

        if email:
            send_mail(
                subject='Query Received | Aayafily Rhythm',
                message='Thank you for contacting us. We will get back to you soon.',
                from_email='kardileakshay17@gmail.com',
                recipient_list=[email],
                fail_silently=False,
            )
            show_popup = True   # ✅ only after success

    return render(request,'AayaApp/Contact.html',{'show_popup': show_popup})

def Musical_view(request):
    return render(request, 'AayaApp/Musical.html',context={})
def Service_view(request):
    return render(request, 'AayaApp/Services.html',context={})

@login_required
def add_cart_view(request,i):
        product = MusicalModel.objects.get(id=i)
        cart_item, created = CartModel.objects.get_or_create(user=request.user,product=product)
        if not created:
            cart_item.quantity += 1
            cart_item.save()
        return redirect('cart')

@login_required
def cart_view(request):
    cart_items = CartModel.objects.filter(user=request.user)
    total = sum(item.total_price()for item in cart_items)
    context = {'cart_items':cart_items, 'total':total}
    return render(request, 'AayaApp/Cart.html',context)

def remove_cart_view(request,i):
    cart_items = CartModel.objects.get(id=i)
    cart_items.delete()
    return redirect('cart')

@login_required
def buy_now_view(request, i):
    product = MusicalModel.objects.get(id=i)
    # store product in session
    request.session['buy_now_product'] = product.id

    return redirect('Checkout')


@login_required
def checkout_view(request):
    product_id = request.session.get('buy_now_product')
    if not product_id:
        return redirect('Shop')

    product = MusicalModel.objects.get(id=product_id)

    client = razorpay.Client(auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET
    ))

    order_amount = product.Price * 100  # paise
    order_currency = "INR"

    razorpay_order = client.order.create({
        "amount": order_amount,
        "currency": order_currency,
        "payment_capture": 1
    })

    if request.method == "POST":
        order = OrderModel.objects.create(
            user=request.user,
            product=product,
            full_name=request.POST['full_name'],
            mobile=request.POST['mobile'],
            address=request.POST['address'],
            city=request.POST['city'],
            pincode=request.POST['pincode'],
            price=product.Price,
            is_paid=False
        )

        request.session['order_id'] = order.id
        return redirect('Order_Success')

    return render(request, 'AayaApp/checkout.html', {
        'product': product,
        'razorpay_order_id': razorpay_order['id'],
        'razorpay_key': settings.RAZORPAY_KEY_ID,
        'amount': order_amount
    })
@login_required
def order_success(request):
    return render(request, 'AayaApp/Order_success.html')

def product_detail(request, i):
    product = MusicalModel.objects.get(id=i)
    return render(request, "AayaApp/product_detail.html", {"product": product})

def Return_Policy_view(request):
    return render(request, 'AayaApp/Return_Policy.html',context={})

def Privacy_Policy_view(request):
    return render(request, 'AayaApp/Privacy_Policy.html',context={})

def Careers_view(request):
    return render(request, 'AayaApp/Careers.html',context={})

def Shipping_Policy_view(request):
    return render(request, 'AayaApp/Shipping_Policy.html',context={})


def Shop_view(request):
    products = MusicalModel.objects.all()
    context = {'products': products}
    return render(request, 'AayaApp/Shop_Now.html', context)



