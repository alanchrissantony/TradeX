from django.db import models
from django.core.validators import MinValueValidator

from apps.utils.models import BaseClass
from apps.categories.models import Category
from apps.utils.constants import MAX_LENGTH_NAME, MAX_DIGIT_PRICE, DECIMAL_PLACES_PRICE, MIN_VALUE_PRICE

# Create your models here.
class Product(BaseClass):
    name = models.CharField(max_length=MAX_LENGTH_NAME)
    description = models.TextField(blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=MAX_DIGIT_PRICE, decimal_places=DECIMAL_PLACES_PRICE, validators=[MinValueValidator(MIN_VALUE_PRICE)])
    stock = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name

