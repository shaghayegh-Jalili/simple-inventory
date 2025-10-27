
from rest_framework import viewsets
from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    # کوئری‌ستی که می‌خواهیم در API نمایش دهیم (تمام محصولات)
    queryset = Product.objects.all().order_by('name')
    # سریالایزری که برای تبدیل داده استفاده می‌شود
    serializer_class = ProductSerializer
