
from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status

from products.models import Supplier, Product


class SupplierModelTests(TestCase):

    def test_create_supplier(self):
        supplier = Supplier.objects.create(
            name="Test Supplier",
            email="supplier@test.com",
            phone="12999999999",
            company="Test Company",
        )

        self.assertEqual(supplier.name, "Test Supplier")
        self.assertEqual(supplier.email, "supplier@test.com")
        self.assertEqual(Supplier.objects.count(), 1)


class ProductModelTests(TestCase):

    def test_new_product_starts_with_zero_stock(self):
        supplier = Supplier.objects.create(
            name="Product Supplier",
            email="product@test.com",
            phone="12988888888",
            company="Product Company",
        )

        product = Product.objects.create(
            name="Test Product",
            sku="TEST001",
            price=50.00,
            supplier=supplier,
        )

        self.assertEqual(product.quantity, 0)


class ProductAPITests(APITestCase):

    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="API Supplier",
            email="api@test.com",
            phone="12977777777",
            company="API Company",
        )

        self.url = "/api/products/"

    def test_create_product(self):
        response = self.client.post(self.url, {
            "name": "API Product",
            "sku": "API001",
            "price": "50.00",
            "supplier": self.supplier.id,
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["quantity"], 0)

    def test_duplicate_sku_is_rejected(self):
        Product.objects.create(
            name="Existing Product",
            sku="DUP001",
            price=20.00,
            supplier=self.supplier,
        )

        response = self.client.post(self.url, {
            "name": "Duplicate Product",
            "sku": "DUP001",
            "price": "30.00",
            "supplier": self.supplier.id,
        })

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_quantity_cannot_be_set_during_product_creation(self):
        response = self.client.post(self.url, {
            "name": "Stock Test Product",
            "sku": "STOCK001",
            "price": "40.00",
            "quantity": 100,
            "supplier": self.supplier.id,
        })

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["quantity"], 0)
