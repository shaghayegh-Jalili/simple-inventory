from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    quantity = models.IntegerField(default=0)
    price = models.DecimalField(max_digits=20, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # نام جدول در دیتابیس MySQL به صورت 'catalog_product' خواهد بود
        verbose_name = "محصول"
        verbose_name_plural = "محصولات"

    def __str__(self):
        # نمایش نام محصول در پنل مدیریت
        return self.name
