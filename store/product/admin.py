from django.contrib import admin
from .models import Product, Brand

#admin.site.register(Product)
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'volume', 'date_create')
admin.site.register(Brand)