from rest_framework.routers import SimpleRouter
from apps.products.views import ProductViewSet
from apps.products.constants import PRODUCT_URL, PRODUCT_BASENAME

router = SimpleRouter()
router.register(PRODUCT_URL, ProductViewSet, basename=PRODUCT_BASENAME)
urlpatterns = router.urls
