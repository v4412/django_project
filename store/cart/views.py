from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect

from product.models import Product

from cart.models import Cart


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_product, created = Cart.objects.get_or_create(user=request.user, product=product)

    if not created:
        cart_product.quantity += 1
        cart_product.save()

    return redirect('cart:cart_detail')


@login_required
def cart_list(request):
    cart_items = Cart.objects.filter(user=request.user)

    total_price =
    for item in cart_items:
        item.product.price * item.quantity
        item.product.save()   