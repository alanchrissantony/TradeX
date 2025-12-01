from django.apps import AppConfig
from apps.orders.constants import ORDERS


class OrdersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = ORDERS
