import jwt
from rest_framework_simplejwt.tokens import RefreshToken

from core.configs.jwt_config import PUBLIC_KEY, PRIVATE_KEY, ALGORITHM

def get_token(user):

    refresh = RefreshToken.for_user(user)

    decoded_access = jwt.decode(
        str(refresh.access_token), PUBLIC_KEY, algorithms=ALGORITHM)

    decoded_access['email'] = user.email

    access = jwt.encode(decoded_access, PRIVATE_KEY, algorithm=ALGORITHM)

    return {
        "refresh": str(refresh),
        "access": str(access),
    }
