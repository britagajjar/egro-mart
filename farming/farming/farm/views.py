from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages 
from django.contrib.auth.models import User

import joblib
import numpy as np
import os
from django.conf import settings

from .models import Farmer, Produce, Sale ,Order, Cart
from .forms import FarmerForm, ProduceForm, SaleForm, OrderForm
from .models import Order
from django.db.models import Sum
from .models import Contact


# ======================
# Home Page
# ======================

@login_required(login_url='/login/')
def index(request):
    return render(request, 'index.html')


# ======================
# Dashboard
# ======================

@login_required(login_url='/login/')
def dashboard(request):

    farmers = Farmer.objects.count()
    produce = Produce.objects.count()
    sales = Sale.objects.count()
    orders = Order.objects.count()

    total_stock = Produce.objects.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    stock_details = Produce.objects.all()

    low_stock = Produce.objects.filter(quantity__lt=10)

    recent_orders = Order.objects.order_by('-id')[:5]

    context = {
        'farmers': farmers,
        'produce': produce,
        'sales': sales,
        'orders': orders,
        'total_stock': total_stock,
        'stock_details': stock_details,
        'low_stock': low_stock,
        'recent_orders': recent_orders,
    }

    return render(request, 'dashboard.html', context)

# ======================
# Farmer Module
# ======================

@login_required(login_url='/login/')
def farmer_list(request):

    farmers = Farmer.objects.all()

    return render(
        request,
        'farmer_list.html',
        {'farmers': farmers}
    )


@login_required(login_url='/login/')
def add_farmer(request):

    if request.method == 'POST':

        form = FarmerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('farmer_list')

    else:
        form = FarmerForm()

    return render(
        request,
        'add_farmer.html',
        {'form': form}
    )


@login_required(login_url='/login/')
def edit_farmer(request, id):

    farmer = get_object_or_404(Farmer, id=id)

    if request.method == 'POST':

        form = FarmerForm(
            request.POST,
            instance=farmer
        )

        if form.is_valid():
            form.save()
            return redirect('farmer_list')

    else:
        form = FarmerForm(instance=farmer)

    return render(
        request,
        'edit_farmer.html',
        {'form': form}
    )


@login_required(login_url='/login/')
def delete_farmer(request, id):

    farmer = get_object_or_404(Farmer, id=id)
    farmer.delete()

    return redirect('farmer_list')


# ======================
# Produce Module
# ======================

@login_required(login_url='/login/')
def produce_list(request):

    produce = Produce.objects.all()

    return render(
        request,
        'produce_list.html',
        {'produce': produce}
    )


@login_required(login_url='/login/')
def add_produce(request):

    if request.method == 'POST':

        form = ProduceForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('produce_list')

    else:
        form = ProduceForm()

    return render(
        request,
        'add_produce.html',
        {'form': form}
    )


@login_required(login_url='/login/')
def edit_produce(request, id):

    produce = get_object_or_404(
        Produce,
        id=id
    )

    if request.method == 'POST':

        form = ProduceForm(
            request.POST,
            instance=produce
        )

        if form.is_valid():
            form.save()
            return redirect('produce_list')

    else:
        form = ProduceForm(instance=produce)

    return render(
        request,
        'edit_produce.html',
        {'form': form}
    )


@login_required(login_url='/login/')
def delete_produce(request, id):

    produce = get_object_or_404(
        Produce,
        id=id
    )

    produce.delete()

    return redirect('produce_list')


# ======================
# Sales Module
# ======================

@login_required(login_url='/login/')
def sale_list(request):

    sales = Sale.objects.all()

    return render(
        request,
        'sale_list.html',
        {'sales': sales}
    )
#==========================
# order model
#==========================

@login_required
def add_order(request):

    if request.method == 'POST':

        form = OrderForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('order_list')

    else:
        form = OrderForm()

    return render(
        request,
        'add_order.html',
        {'form': form}
    )


from django.shortcuts import render, redirect, get_object_or_404
from .models import Order
from .forms import OrderForm

def edit_order(request, id):

    order = get_object_or_404(Order, id=id)

    if request.method == "POST":

        form = OrderForm(
            request.POST,
            instance=order
        )

        if form.is_valid():
            form.save()   # updated_date is updated automatically
            return redirect('order_list')

    else:
        form = OrderForm(instance=order)

    return render(
        request,
        'edit_order.html',
        {'form': form}
    )

   



@login_required(login_url='/login/')
def delete_order(request, id):

    order = get_object_or_404(Order, id=id)

    order.delete()

    return redirect('order_list')


@login_required
def order_list(request):

    orders = Order.objects.all()

    return render(
        request,
        'order_list.html',
        {'orders': orders}
    )


@login_required(login_url='/login/')
def add_sale(request):

    if request.method == 'POST':

        form = SaleForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('sale_list')

    else:
        form = SaleForm()

    return render(
        request,
        'add_sale.html',
        {'form': form}
    )


@login_required(login_url='/login/')
def edit_sale(request, id):

    sale = get_object_or_404(
        Sale,
        id=id
    )

    if request.method == 'POST':

        form = SaleForm(
            request.POST,
            instance=sale
        )

        if form.is_valid():
            form.save()
            return redirect('sale_list')

    else:
        form = SaleForm(instance=sale)

    return render(
        request,
        'edit_sale.html',
        {'form': form}
    )


@login_required(login_url='/login/')
def delete_sale(request, id):

    sale = get_object_or_404(
        Sale,
        id=id
    )

    sale.delete()

    return redirect('sale_list')


# ======================
# Registration
# ======================

def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, password=password)
        user.save()

        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, "register.html")

# ======================
# Login
# ======================

def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, "Invalid credentials")
            return render(request, "login.html")

    return render(request, "login.html")

# ======================
# Logout
# ======================

def user_logout(request):

    logout(request)

    return redirect('/login/')


#=============================== ml ====================

def crop_recommendation(request):

    crops = []

    if request.method == "POST":

        temperature = float(request.POST['temperature'])
        rainfall = float(request.POST['rainfall'])
        humidity = float(request.POST['humidity'])

        # 🌡️ Cold climate
        if temperature < 20:
            crops = ["Wheat", "Barley", "Peas", "Mustard"]

        # 🌤️ Moderate climate
        elif 20 <= temperature <= 30:
            if rainfall > 100:
                crops = ["Rice", "Sugarcane", "Maize"]
            else:
                crops = ["Groundnut", "Soybean", "Cotton"]

        # 🔥 Hot climate
        elif temperature > 30:
            if rainfall < 60:
                crops = ["Millet (Bajra)", "Jowar", "Sesame"]
            else:
                crops = ["Sunflower", "Maize"]

        # 🌧️ High humidity bonus
        if humidity > 80:
            crops.append("Jute (high humidity crop)")

    return render(request, "crop_recommendation.html", {
        "crops": crops
    })


#====================================ml2==================

def fertilizer_prediction(request):

    prediction = None

    if request.method == "POST":

        temp = float(request.POST['temperature'])
        humidity = float(request.POST['humidity'])
        moisture = float(request.POST['moisture'])
        soil = request.POST['soil']
        crop = request.POST['crop']
        nitrogen = float(request.POST['nitrogen'])
        potassium = float(request.POST['potassium'])
        phosphorous = float(request.POST['phosphorous'])

        base_path = os.path.join(
            settings.BASE_DIR,
            "farming",
            "ml_model"
        )

        model = joblib.load(
            os.path.join(base_path, "fertilizer_model.pkl")
        )

        soil_encoder = joblib.load(
            os.path.join(base_path, "soil_encoder.pkl")
        )

        crop_encoder = joblib.load(
            os.path.join(base_path, "crop_encoder.pkl")
        )

        fert_encoder = joblib.load(
            os.path.join(base_path, "fert_encoder.pkl")
        )

        soil = soil_encoder.transform([soil])[0]
        crop = crop_encoder.transform([crop])[0]

        data = [[
            temp,
            humidity,
            moisture,
            soil,
            crop,
            nitrogen,
            potassium,
            phosphorous
        ]]

        result = model.predict(data)

        prediction = fert_encoder.inverse_transform(result)[0]

        print("Prediction =", prediction)

    return render(
        request,
        "fertilizer.html",
        {"prediction": prediction}
    )


def about(request):
    return render(request, "about.html")


def contact(request):

    if request.method == "POST":

        Contact.objects.create(
            name=request.POST["name"],
            email=request.POST["email"],
            subject=request.POST["subject"],
            message=request.POST["message"]
        )

        messages.success(request, "Message Sent Successfully!")

        return redirect("contact")

    return render(request, "contact.html")    


#=======================shop==================  
def shop(request):

    produce = Produce.objects.all()

    return render(request, "shop.html", {
        "produce": produce
    })


#====================cart==================
from django.shortcuts import render, redirect, get_object_or_404

cart_items = []

@login_required(login_url='/login/')
def add_to_cart(request, id):

    product = get_object_or_404(Produce, id=id)

    cart_items.append(product)

    messages.success(request, "Product Added To Cart")

    return redirect("cart")


@login_required(login_url='/login/')
def cart(request):

    total = 0

    for item in cart_items:
        total += item.price

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total": total
    })


@login_required(login_url='/login/')
def remove_from_cart(request, id):

    global cart_items

    cart_items = [item for item in cart_items if item.id != id]

    messages.success(request, "Item Removed")

    return redirect("cart")


#=======================check out=================================
@login_required
def checkout(request):

    if len(cart_items) == 0:
        messages.error(request, "Your Cart is Empty")
        return redirect("cart")

    total = sum(item.price for item in cart_items)

    if request.method == "POST":

        for item in cart_items:

            # Fresh data from database
            product = Produce.objects.get(id=item.id)

            if product.quantity <= 0:
                messages.error(request, f"{product.product_name} is Out of Stock")
                return redirect("cart")

            # Reduce Stock
            product.quantity -= 1
            product.save()

            # Create Order
            Order.objects.create(
                customer_name=request.user.username,
                product_name=product.product_name,
                quantity=1,
                status="Pending"
            )

            # Create Sale
            Sale.objects.create(
                produce=product,
                buyer_name=request.user.username,
                quantity_sold=1
            )

        cart_items.clear()

        messages.success(request, "Order Placed Successfully")
        return redirect("order_success")

    return render(request, "checkout.html", {
        "cart_items": cart_items,
        "total": total
    })
       
@login_required
def place_order(request):

    if request.method == "POST":

        customer = request.POST["customer_name"]

        for item in cart_items:

            Order.objects.create(

                customer_name=customer,

                product_name=item.product_name,

                quantity=1,

                status="Pending"

            )

        cart_items.clear()

        return redirect("order_success")    

def order_success(request):

    return render(request, "order_success.html")    

        