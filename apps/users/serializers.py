from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed

from apps.users.utils import get_token
from apps.users.models import User, UserAddress
from apps.users.constants import UserCustomMessages
from apps.users.constants import ZIPCODE_MAX_VALUE, ZIPCODE_MIN_VALUE

class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = '__all__'
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class UserAddressSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserAddress
        fields = '__all__'

    def validate_zipcode(self, value):

        if value < ZIPCODE_MIN_VALUE or value > ZIPCODE_MAX_VALUE:
            raise serializers.ValidationError(
                UserCustomMessages.VALIDATE_ZIPCODE)
        return value


class UserTokenObtainPairSerializer(serializers.Serializer):

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        if not password:
            raise serializers.ValidationError(
                UserCustomMessages.REQUIRED_PASSWORD)

        user = authenticate(email=email, password=password)

        if not user:
            raise AuthenticationFailed(UserCustomMessages.INVALID_CREDENTIALS)

        if not user.is_active:
            raise AuthenticationFailed(UserCustomMessages.BLOCKED_USER)

        attrs["user"] = user
        return attrs

    def create(self, validated_data):
        user = validated_data["user"]
        token = get_token(user)

        return token
