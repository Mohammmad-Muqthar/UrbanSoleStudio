import razorpay
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from orders.models import Order
from cart.models import Cart


def initiate_payment(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    payment = client.order.create({
        "amount": int(order.total_amount * 100),
        "currency": "INR",
        "payment_capture": 1
    })

    # save razorpay order id
    order.razorpay_order_id = payment['id']
    order.save()

    return render(request, "payments/payment.html", {
        "payment": payment,
        "order": order,
        "key": settings.RAZORPAY_KEY_ID
    })


def payment_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # ✅ mark paid
    order.status = "Paid"
    order.save()
    

    # ✅ clear cart
    cart = Cart.objects.filter(user=request.user).first()
    if cart:
        cart.items.all().delete()

    return redirect('order_status', order.id)


from django.shortcuts import redirect, get_object_or_404
from orders.models import Order

def cod_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # ✅ mark as COD (not paid)
    order.status = "COD"
    order.save()

    return redirect('order_status', order.id)