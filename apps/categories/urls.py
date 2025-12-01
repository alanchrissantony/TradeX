from rest_framework.routers import SimpleRouter

from apps.categories.views import CategoryViewSet
from apps.categories.constants import CATEGORY_URL, CATEGORY_BASENAME

router = SimpleRouter()
router.register(CATEGORY_URL, CategoryViewSet, basename=CATEGORY_BASENAME)

urlpatterns = router.urls
