from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError, NotFound

from django.core.exceptions import ValidationError as DjangoValidationError

from .models import PurchaseOrder, PurchaseOrderItem
from .serializers import (
    PurchaseOrderSerializer,
    PurchaseOrderItemSerializer,
)
from .services import receive_purchase_order


class PurchaseOrderViewSet(viewsets.ModelViewSet):
    queryset = PurchaseOrder.objects.prefetch_related("items").all()
    serializer_class = PurchaseOrderSerializer


class PurchaseOrderItemViewSet(viewsets.ModelViewSet):
    queryset = PurchaseOrderItem.objects.select_related(
        "purchase_order",
        "product",
    ).all()
    serializer_class = PurchaseOrderItemSerializer


class PurchaseOrderReceiveView(APIView):

    def post(self, request, pk):

        try:
            purchase_order = receive_purchase_order(pk)

        except PurchaseOrder.DoesNotExist:
            raise NotFound("Purchase order not found.")

        except DjangoValidationError as error:
            raise ValidationError(str(error))

        serializer = PurchaseOrderSerializer(purchase_order)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )