import os
from datetime import timedelta


KEYS_DIR = "envs/keys/"
PRIVATE_FILE = os.getenv("PRIVATE_FILE")
PUBLIC_FILE = os.getenv("PUBLIC_FILE")


with open(KEYS_DIR+PRIVATE_FILE, "r") as file:
    PRIVATE_KEY = file.read()

with open(KEYS_DIR+PUBLIC_FILE, "r") as file:
    PUBLIC_KEY = file.read()


ACCESS_TOKEN_LIFETIME = timedelta(minutes=int(os.getenv("ACCESS_TOKEN_LIFETIME_MINUTES")))
REFRESH_TOKEN_LIFETIME = timedelta(days=int(os.getenv("REFRESH_TOKEN_LIFETIME_DAYS")))
SLIDING_TOKEN_LIFETIME = timedelta(minutes=int(os.getenv("SLIDING_TOKEN_LIFETIME_MINUTES")))
SLIDING_TOKEN_REFRESH_LIFETIME = timedelta(days=int(os.getenv("SLIDING_TOKEN_REFRESH_LIFETIME_DAYS")))
ALGORITHM = os.getenv("ALGORITHM")


SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": ACCESS_TOKEN_LIFETIME,
    "REFRESH_TOKEN_LIFETIME": REFRESH_TOKEN_LIFETIME,
    "ROTATE_REFRESH_TOKENS": False,
    "BLACKLIST_AFTER_ROTATION": True,
    "UPDATE_LAST_LOGIN": False,

    "ALGORITHM": ALGORITHM,
    "SIGNING_KEY": PRIVATE_KEY,
    "VERIFYING_KEY": PUBLIC_KEY,
    "AUDIENCE": None,
    "ISSUER": None,

    "AUTH_HEADER_TYPES": ("Bearer"),
    "AUTH_HEADER_NAME": "HTTP_AUTHORIZATION",
    "USER_ID_FIELD": "id",
    "USER_ID_CLAIM": "user_id",

    "AUTH_TOKEN_CLASSES": ("rest_framework_simplejwt.tokens.AccessToken",),
    "TOKEN_TYPE_CLAIM": "token_type",
    "TOKEN_USER_CLASS": "rest_framework_simplejwt.models.TokenUser",

    "JTI_CLAIM": "jti",
    "SLIDING_TOKEN_REFRESH_EXP_CLAIM": "refresh_exp",
    "SLIDING_TOKEN_LIFETIME": SLIDING_TOKEN_LIFETIME,
    "SLIDING_TOKEN_REFRESH_LIFETIME": SLIDING_TOKEN_REFRESH_LIFETIME,
}
