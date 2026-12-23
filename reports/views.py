from rest_framework import generics
from django.db import models

from products.models import Product
from products.serializers import ProductSerializer


class LowStockReportView(generics.ListAPIView):
    serializer_class = ProductSerializer

    def get_queryset(self):
        return Product.objects.filter(
            quantity__lte=models.F("min_stock")
        )