from rest_framework.routers import SimpleRouter

from apps.orders.views import OrderViewset
from apps.orders.constants import ORDER_URL, ORDER_BASENAME

router = SimpleRouter()

router.register(ORDER_URL, OrderViewset, basename=ORDER_BASENAME)

urlpatterns = router.urls
