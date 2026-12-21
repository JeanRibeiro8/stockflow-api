from django.db import transaction
from django.core.exceptions import ValidationError

from .models import PurchaseOrder
from inventory.services import register_stock_movement
from inventory.models import StockMovement