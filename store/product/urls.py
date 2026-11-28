from django.urls import path
from .views import *

app_name = 'product'

urlpatterns = [
    path('', home_page, name='home'),
    path('detail/<int:product_id>/', product_detail, name='detail'),
]
