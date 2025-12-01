from django.db import models
from django.core.validators import MinValueValidator

from apps.products.models import Product
from apps.utils.models import TimeStampClass
from apps.users.models import User, UserAddress
from apps.orders.constants import PAYMENT_METHOD, PAYMENT_STATUS, ORDER_STATUS
from apps.utils.constants import MAX_LENGTH_NAME, MAX_DIGIT_PRICE, DECIMAL_PLACES_PRICE, MIN_VALUE_PRICE


# Create your models here.
class Payment(TimeStampClass):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='payments')
    payment_method = models.CharField(
        max_length=MAX_LENGTH_NAME, choices=PAYMENT_METHOD, default=PAYMENT_METHOD.CASH)
    payment_status = models.CharField(
        max_length=MAX_LENGTH_NAME, choices=PAYMENT_STATUS, default=PAYMENT_STATUS.PENDING)
    amount = models.DecimalField(max_digits=MAX_DIGIT_PRICE, decimal_places=DECIMAL_PLACES_PRICE, validators=[
                                 MinValueValidator(MIN_VALUE_PRICE)])

    def __str__(self):
        return f"{self.user} - {self.id}"


class Order(TimeStampClass):
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='orders')
    address = models.ForeignKey(
        UserAddress, on_delete=models.CASCADE, related_name='orders')
    payment = models.ForeignKey(
        Payment, on_delete=models.CASCADE, related_name='orders')
    order_status = models.CharField(
        max_length=MAX_LENGTH_NAME, choices=ORDER_STATUS, default=ORDER_STATUS.PENDING)


class OrderItem(TimeStampClass):

    order = models.ForeignKey(
        Order, on_delete=models.CASCADE, related_name='order_items')
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, related_name='order_items')
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.order.user} - {self.product}"
