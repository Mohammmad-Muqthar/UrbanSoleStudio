from django.shortcuts import get_object_or_404, redirect
from .models import Cart, CartItem
from products.models import Product

from django.http import JsonResponse

def add_to_cart(request, product_id):
    if request.method == "POST":

        product = get_object_or_404(Product, id=product_id)
        size = request.POST.get('size')

        cart, created = Cart.objects.get_or_create(user=request.user)

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            size=size
        )

        if not created:
            cart_item.quantity += 1
            cart_item.save()

        return JsonResponse({'message': 'Product added to cart'})



from django.shortcuts import render

def cart_detail(request):
    cart = Cart.objects.filter(user=request.user).first()

    total = 0
    if cart:
        for item in cart.items.all():
            total += item.total_price()

    return render(request, 'cart/cart_detail.html', {
        'cart': cart,
        'total': total
    })

def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()
    return redirect('cart_detail')



def increase_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.quantity += 1
    item.save()
    return redirect('cart_detail')


def decrease_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()
    return redirect('cart_detail')