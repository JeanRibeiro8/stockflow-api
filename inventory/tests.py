
from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status

from products.models import Supplier, Product
from inventory.models import StockMovement


class StockMovementAPITests(APITestCase):

    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="Inventory Supplier",
            email="inventory@test.com",
            phone="12966666666",
            company="Inventory Company",
        )

        self.product = Product.objects.create(
            name="Inventory Product",
            sku="INV001",
            price=50.00,
            quantity=10,
            supplier=self.supplier,
        )

        self.url = "/api/inventory/movements/create/"

    def test_register_stock_entry(self):
        response = self.client.post(self.url, {
            "product": self.product.id,
            "movement_type": "ENTRY",
            "quantity": 5,
            "reason": "Test entry",
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.product.refresh_from_db()

        self.assertEqual(self.product.quantity, 15)
        self.assertEqual(StockMovement.objects.count(), 1)

    def test_register_stock_exit(self):
        response = self.client.post(self.url, {
            "product": self.product.id,
            "movement_type": "EXIT",
            "quantity": 3,
            "reason": "Test exit",
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        self.product.refresh_from_db()

        self.assertEqual(self.product.quantity, 7)

    def test_reject_exit_with_insufficient_stock(self):
        response = self.client.post(self.url, {
            "product": self.product.id,
            "movement_type": "EXIT",
            "quantity": 20,
            "reason": "Insufficient stock test",
        })

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        self.product.refresh_from_db()

        self.assertEqual(self.product.quantity, 10)
        self.assertEqual(StockMovement.objects.count(), 0)

    def test_reject_zero_quantity(self):
        response = self.client.post(self.url, {
            "product": self.product.id,
            "movement_type": "ENTRY",
            "quantity": 0,
            "reason": "Zero quantity test",
        })

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        self.product.refresh_from_db()

        self.assertEqual(self.product.quantity, 10)

    def test_reject_invalid_movement_type(self):
        response = self.client.post(self.url, {
            "product": self.product.id,
            "movement_type": "TRANSFER",
            "quantity": 1,
            "reason": "Invalid movement test",
        })

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        self.product.refresh_from_db()

        self.assertEqual(self.product.quantity, 10)

    def test_reject_nonexistent_product(self):
        response = self.client.post(self.url, {
            "product": 99999,
            "movement_type": "ENTRY",
            "quantity": 5,
            "reason": "Missing product test",
        })

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_list_stock_movements(self):
        self.client.post(self.url, {
            "product": self.product.id,
            "movement_type": "ENTRY",
            "quantity": 5,
            "reason": "Listing test",
        })

        response = self.client.get("/api/inventory/movements/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data["results"]), 1)
