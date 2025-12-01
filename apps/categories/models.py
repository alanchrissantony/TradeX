from django.db import models

from apps.utils.models import BaseClass
from apps.utils.constants import MAX_LENGTH_NAME

# Create your models here.


class Category(BaseClass):
    title = models.CharField(max_length=MAX_LENGTH_NAME)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title
