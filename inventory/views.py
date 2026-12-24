from dbm import error

from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError, NotFound

from django.core.exceptions import ValidationError as DjangoValidationError

from .models import StockMovement
from .serializers import StockMovementSerializer
from .services import register_stock_movement


class StockMovementListView(generics.ListAPIView):
    queryset = StockMovement.objects.all().order_by("id")
    serializer_class = StockMovementSerializer


class StockMovementCreateView(APIView):

    def post(self, request):

        product_id = request.data.get("product")
        movement_type = request.data.get("movement_type")
        quantity = request.data.get("quantity")
        reason = request.data.get("reason")

        try:
            movement = register_stock_movement(
                product_id=product_id,
                movement_type=movement_type,
                quantity=int(quantity),
                reason=reason,
            )

        except StockMovement.product.field.related_model.DoesNotExist:
            raise NotFound("Product not found.")
        except (DjangoValidationError, ValueError, TypeError) as error:
            raise ValidationError(str(error))

        serializer = StockMovementSerializer(movement)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )