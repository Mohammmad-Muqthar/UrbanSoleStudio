from django.shortcuts import render, redirect,get_object_or_404
from cart.models import Cart
from .models import Order, OrderItem
from django.http import HttpResponse


# 🛒 Checkout Page
def checkout(request):
    cart = Cart.objects.filter(user=request.user).first()

    # 🚫 If cart is empty, go back
    if not cart or cart.items.count() == 0:
        return redirect('cart_detail')

    # 💰 Calculate total
    total = 0
    for item in cart.items.all():
        total += item.total_price()

    # 🧾 When form is submitted
    if request.method == "POST":
        name = request.POST.get('name')
        street = request.POST.get('street')
        city = request.POST.get('city')
        pincode = request.POST.get('pincode')

# combine into one address
        address = f"{street}, {city}, {pincode}"
        phone = request.POST.get('phone')

        # ✅ Create Order
        order = Order.objects.create(
            user=request.user,
            name=name,
            address=address,
            phone=phone,
            total_amount=total
        )

        # ✅ Create Order Items
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price,
                size=item.size
            )

        # 🧹 Clear cart after order
        cart.items.all().delete()

        return redirect('initiate_payment', order.id)

    return render(request, 'orders/checkout.html', {
        'cart': cart,
        'total': total
    })


# 🎉 Success Page


def order_status(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # 🔥 clear cart AFTER success
    cart = Cart.objects.filter(user=request.user).first()
    if cart:
        cart.items.all().delete()

    return render(request, 'orders/order_status.html', {
        'order': order
    })


#my order
from django.shortcuts import render
from .models import Order

def my_orders(request):
    if not request.user.is_authenticated:
        return redirect('login')

    orders = Order.objects.filter(user=request.user).order_by('-created_at')

    return render(request, 'orders/my_orders.html', {
        'orders': orders
    })