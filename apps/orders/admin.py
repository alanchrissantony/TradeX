from django.contrib import admin
from apps.orders.models import Order

# Register your models here.


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = ('id', 'user', 'address', 'payment',
                    'order_status', 'created_at', 'updated_at')

    ordering = ('-created_at',)

    search_fields = ('user__email', 'user__phone', 'orders_status')

    readonly_fields = ('created_at', 'updated_at')
