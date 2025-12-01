import os
from celery import Celery

from core.constants import CELERY, MAIN


os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

app = Celery(MAIN)
app.config_from_object('django.conf:settings', namespace=CELERY)
app.autodiscover_tasks()

