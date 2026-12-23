from django.urls import path

from .views import (
    StockMovementListView,
    StockMovementCreateView,
)


urlpatterns = [
    path(
        "movements/",
        StockMovementListView.as_view(),
        name="stock-movements",
    ),
    path(
        "movements/create/",
        StockMovementCreateView.as_view(),
        name="stock-movement-create",
    ),
]