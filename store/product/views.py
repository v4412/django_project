from decimal import Decimal

from django.shortcuts import render
from .models import Product


def home_page(request):
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')

    date_order = request.GET.get('date_order', 'newest')

    products = Product.objects.all()

    if min_price:
        products = products.filter(price__gte=Decimal(min_price))
    if max_price:
        products = products.filter(price__lte=Decimal(max_price))

    if date_order == 'newest':
        products = products.order_by('-date_create')
    if date_order == 'oldest':
        products = products.order_by('date_create')



    context = {'products': products, 'min_price': min_price, 'max_price': max_price, 'date_order': date_order}

    return render(request, 'products/product_list.html', context)


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)

    context = {'product': product}

    return render(request, 'products/product_detail.html', context)