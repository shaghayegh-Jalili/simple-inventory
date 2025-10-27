from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        # مدلی که می‌خواهیم تبدیل کنیم
        model = Product
        # فیلدهایی از مدل که می‌خوام در API نمایش داده شوند
        fields = ('id', 'name', 'quantity', 'price')
