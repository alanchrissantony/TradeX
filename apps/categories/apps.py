from django.apps import AppConfig
from apps.categories.constants import CATEGORIES


class CategoriesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = CATEGORIES
