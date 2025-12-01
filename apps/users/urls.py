from django.urls import path
from rest_framework.routers import SimpleRouter
from rest_framework_simplejwt.views import TokenRefreshView

from apps.users.views import UserViewset, UserAddressViewset, UserTokenObtainPairView
from apps.users.constants import USER_URL, USER_ADDRESS_URL, TOKEN_URL, REFRESH_TOKEN_URL
from apps.users.constants import USER_BASENAME, USER_ADDRESS_BASENAME, TOKEN_BASENAME, REFRESH_TOKEN_BASENAME



router = SimpleRouter()

router.register(USER_ADDRESS_URL, UserAddressViewset,
                basename=USER_ADDRESS_BASENAME)
router.register(USER_URL, UserViewset, basename=USER_BASENAME)


urlpatterns = [
    path(TOKEN_URL, UserTokenObtainPairView.as_view(), name=TOKEN_BASENAME),
    path(REFRESH_TOKEN_URL, TokenRefreshView.as_view(),
         name=REFRESH_TOKEN_BASENAME),
] + router.urls
