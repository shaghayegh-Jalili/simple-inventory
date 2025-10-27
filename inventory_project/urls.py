# inventory_project/urls.py

from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from catalog.views import ProductViewSet

# ساخت روتر
router = routers.DefaultRouter()
# ثبت ویوست ما در مسیر 'products'
router.register(r'products', ProductViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    # اضافه کردن مسیرهای API در مسیر 'api/'
    path('api/', include(router.urls)),
]