from django.shortcuts import render, redirect
from .models import Product


def home_page(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})

def detail_product(request, product_id):
    product = Product.objects.get(pk=product_id)
    return redirect('product:home')
    #return render(request, 'products/product_detail.html', {'product': product})