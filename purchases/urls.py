from rest_framework.routers import DefaultRouter

from .views import (
    PurchaseOrderViewSet,
    PurchaseOrderItemViewSet,
)

from .views import (
    PurchaseOrderViewSet,
    PurchaseOrderItemViewSet,
    PurchaseOrderReceiveView,
)


router = DefaultRouter()

router.register(
    "purchase-orders",
    PurchaseOrderViewSet,
)

router.register(
    "purchase-order-items",
    PurchaseOrderItemViewSet,
)

urlpatterns = router.urls
from django.urls import path

urlpatterns = router.urls + [
    path(
        "purchase-orders/<int:pk>/receive/",
        PurchaseOrderReceiveView.as_view(),
        name="purchase-order-receive",
    ),
]