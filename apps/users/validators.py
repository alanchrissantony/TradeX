from django.core.validators import RegexValidator
from apps.users.constants import UserCustomMessages

phone_validator = RegexValidator(
    regex=r'^[6-9]\d{9}$',
    message=UserCustomMessages.VALIDATE_PHONE
)
