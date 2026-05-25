from django.contrib import admin

from .models import Buyer, Cart, Product


@admin.register(Buyer)
class BuyerAdmin(admin.ModelAdmin):
    list_display = ['name', 'email']
    search_fields = ['name', 'email']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']
    search_fields = ['name']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'buyer', 'status', 'created_at', 'products_count']
    list_filter = ['status', ('created_at', admin.DateFieldListFilter)]
    search_fields = ['buyer__name', 'buyer__email', 'status']
    filter_horizontal = ['products']

    def products_count(self, obj):
        return obj.products.count()

    products_count.short_description = 'Кол-во товаров'
