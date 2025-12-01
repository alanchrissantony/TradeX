from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

from apps.users.constants import STATE
from apps.utils.models import TimeStampClass
from apps.users.validators import phone_validator
from apps.users.constants import UserCustomMessages
from apps.users.constants import UserCustomMessages
from apps.utils.constants import MAX_LENGTH_NAME, MAX_LENGTH_PHONE
# Create your models here.


class UserManager(BaseUserManager):

    def create_user(self, email, phone, password=None, **extra_fields):

        if not email:
            raise ValueError(UserCustomMessages.REQUIRED_EMAIL)

        if not phone:
            raise ValueError(UserCustomMessages.REQUIRED_PHONE)

        email = self.normalize_email(email)
        extra_fields.setdefault("is_active", True)

        user = self.model(email=email, phone=phone, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, email, phone, password=None, **extra_fields):

        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        return self.create_user(email, phone, password, **extra_fields)


class User(TimeStampClass, AbstractUser):

    username = None
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=MAX_LENGTH_PHONE,
                             unique=True, validators=[phone_validator])

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['phone']

    objects = UserManager()

    def __str__(self):
        return self.email


class UserAddress(models.Model):

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='addresses')
    address = models.CharField(max_length=MAX_LENGTH_NAME)
    city = models.CharField(max_length=MAX_LENGTH_NAME)
    state = models.CharField(max_length=MAX_LENGTH_NAME,
                             choices=STATE, default=STATE.KARNATAKA)
    zipcode = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.user} - {self.city}"
