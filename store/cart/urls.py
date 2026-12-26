from django.urls import path
from .views import *

app_name = 'cart'

urlpatterns = [
    path('add_to_cart/<int:product_id>', add_to_cart, name='add_to_cart'),
    path('cart', cart_list, name='cart_list'),
    path('update/cart/<int:product_id>', update_cart, name='update_cart'),
    path('delete/cart/<int:product_id>', delete_from_cart, name='delete_from_cart'),
]