from django.db.models.enums import TextChoices

ORDERS = 'apps.orders'

# URLS
ORDER_URL = 'orders'
ORDER_BASENAME = 'orders'


class PAYMENT_METHOD(TextChoices):
    DEBIT = "debit", "Debit Card"
    CREDIT = "credit", "Credit Card"
    UPI = "upi", "UPI"
    CASH = "cash", "Cash on Delivery"


class PAYMENT_STATUS(TextChoices):
    PENDING = "pending", "Pending"
    SUCCESS = "success", "Success"
    FAILED = "failed", "Failed"
    CANCELLED = "cancelled", "Cancelled"


class ORDER_STATUS(TextChoices):
    PENDING = "pending", "Pending"
    SHIPPED = "shipped", "Shipped"
    DELIVERED = "delivered", "delivered"
    RETURNED = "returned", "Returned"
    CANCELLED = "cancelled", "Cancelled"


class OrderCustomMessages:

    ORDER_DELETION = "Order & payment deleted"
    VALIDATE_PRODUCT_QUANTITY = "Requested quantity exceeds available stock."
