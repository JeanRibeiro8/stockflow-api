
from rest_framework.test import APITestCase
from rest_framework import status

from products.models import Supplier, Product
from purchases.models import PurchaseOrder, PurchaseOrderItem
from inventory.models import StockMovement


class PurchaseOrderAPITests(APITestCase):

    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="Purchase Supplier",
            email="purchase@test.com",
            phone="12955555555",
            company="Purchase Company",
        )

        self.product = Product.objects.create(
            name="Purchase Product",
            sku="PUR001",
            price=50.00,
            quantity=10,
            supplier=self.supplier,
        )

        self.orders_url = "/api/purchases/purchase-orders/"
        self.items_url = "/api/purchases/purchase-order-items/"

        self.order = PurchaseOrder.objects.create(
            supplier=self.supplier,
        )

        self.item = PurchaseOrderItem.objects.create(
            purchase_order=self.order,
            product=self.product,
            quantity=5,
            unit_price=40.00,
        )

    def test_create_purchase_order(self):
        response = self.client.post(self.orders_url, {
            "supplier": self.supplier.id,
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["status"], "PENDING")

    def test_create_purchase_order_item(self):
        response = self.client.post(self.items_url, {
            "purchase_order": self.order.id,
            "product": self.product.id,
            "quantity": 3,
            "unit_price": "45.00",
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_receive_purchase_order(self):
        response = self.client.post(
            f"{self.orders_url}{self.order.id}/receive/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["status"], "RECEIVED")

        self.product.refresh_from_db()

        self.assertEqual(self.product.quantity, 15)
        self.assertEqual(StockMovement.objects.count(), 1)

    def test_cannot_receive_purchase_order_twice(self):
        self.client.post(
            f"{self.orders_url}{self.order.id}/receive/"
        )

        response = self.client.post(
            f"{self.orders_url}{self.order.id}/receive/"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        self.product.refresh_from_db()

        self.assertEqual(self.product.quantity, 15)
        self.assertEqual(StockMovement.objects.count(), 1)

    def test_cannot_receive_cancelled_purchase_order(self):
        self.order.status = PurchaseOrder.Status.CANCELLED
        self.order.save()

        response = self.client.post(
            f"{self.orders_url}{self.order.id}/receive/"
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        self.product.refresh_from_db()

        self.assertEqual(self.product.quantity, 10)
        self.assertEqual(StockMovement.objects.count(), 0)

    def test_receive_nonexistent_purchase_order(self):
        response = self.client.post(
            f"{self.orders_url}99999/receive/"
        )

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
