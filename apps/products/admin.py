from django.contrib import admin
from apps.products.models import Product

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    search_fields = ('name', 'category', 'price')

    ordering = ('created_at',)

    readonly_fields = ('created_at', 'updated_at')