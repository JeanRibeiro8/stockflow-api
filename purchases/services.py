
from django.db import transaction
from django.core.exceptions import ValidationError

from .models import PurchaseOrder
from inventory.services import register_stock_movement
from inventory.models import StockMovement


@transaction.atomic
def receive_purchase_order(purchase_order_id):

    purchase_order = PurchaseOrder.objects.select_for_update().get(
        pk=purchase_order_id
    )

    if purchase_order.status != PurchaseOrder.Status.PENDING:
        raise ValidationError("Only pending purchase orders can be received.")

    for item in purchase_order.items.all():
        register_stock_movement(
            product_id=item.product_id,
            movement_type=StockMovement.MovementType.ENTRY,
            quantity=item.quantity,
            reason=f"Purchase Order #{purchase_order.id}",
        )

    purchase_order.status = PurchaseOrder.Status.RECEIVED
    purchase_order.save(update_fields=["status", "updated_at"])

    return purchase_order
