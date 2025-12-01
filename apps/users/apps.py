from django.apps import AppConfig
from apps.users.constants import USERS


class UserConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = USERS
