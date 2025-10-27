from django.contrib import admin
from .models import Product


# ثبت مدل
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity', 'price', 'created_at')
    search_fields = ('name', 'description')
