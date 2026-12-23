from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, SupplierViewSet


router = DefaultRouter()

router.register("products", ProductViewSet)
router.register("suppliers", SupplierViewSet)

urlpatterns = router.urls