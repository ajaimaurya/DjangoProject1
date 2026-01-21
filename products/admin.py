from django.contrib import admin

# Register your models here.

from .models import Product


class ProductManager(admin.ModelAdmin):
    list_display=('name','price','stock','created_at')
    list_filter=('is_active',)
    search_fields=('name',)
    ordering=('-created_at',)


admin.site.register(Product,ProductManager)