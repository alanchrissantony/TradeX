from django.apps import AppConfig
from apps.products.constants import PRODUCTS


class ProductsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = PRODUCTS
