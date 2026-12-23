from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("products.urls")),
    path("api/inventory/", include("inventory.urls")),
    path("api/purchases/", include("purchases.urls")),
    path("api/reports/", include("reports.urls")),
]