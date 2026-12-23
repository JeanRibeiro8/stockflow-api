
# Register product entries and exits.
# Prevent negative stock or invalid quantities.
# Register stock movements.
# Receive purchase orders and update inventory.

from django.db import transaction
from django.core.exceptions import ValidationError

from products.models import Product
from rest_framework import serializers

from .models import StockMovement


class StockMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMovement
        fields = "__all__"
        read_only_fields = ["created_at"]




@transaction.atomic
def register_stock_movement(product_id, movement_type, quantity, reason):

    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")

    product = Product.objects.select_for_update().get(pk=product_id)

    if movement_type == StockMovement.MovementType.ENTRY:
        product.quantity += quantity

    elif movement_type == StockMovement.MovementType.EXIT:
        if product.quantity < quantity:
            raise ValidationError("Insufficient stock.")

        product.quantity -= quantity

    else:
        raise ValidationError("Invalid movement type.")

    product.save(update_fields=["quantity", "updated_at"])

    movement = StockMovement.objects.create(
        product=product,
        movement_type=movement_type,
        quantity=quantity,
        reason=reason,
    )

    return movement
