# inventory_project/urls.py

from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from catalog.views import ProductViewSet, home_view, product_list_view
# ساخت روتر
router = routers.DefaultRouter()
# ثبت ویوست ما در مسیر 'products'
router.register(r'products', ProductViewSet, basename='api')

urlpatterns = [
    path('', home_view, name='home'),
    path('products/', product_list_view, name='product-list'),
    path('admin/', admin.site.urls),
    # اضافه کردن مسیرهای API در مسیر 'api/'
    path('api/', include((router.urls, 'api'), namespace='api')),
]
