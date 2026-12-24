
from rest_framework.test import APITestCase
from rest_framework import status

from products.models import Supplier, Product


class LowStockReportTests(APITestCase):

    def setUp(self):
        self.supplier = Supplier.objects.create(
            name="Report Supplier",
            email="report@test.com",
            phone="12944444444",
            company="Report Company",
        )

        self.url = "/api/reports/low-stock/"

    def create_product(self, name, sku, quantity, min_stock):
        return Product.objects.create(
            name=name,
            sku=sku,
            price=50.00,
            quantity=quantity,
            min_stock=min_stock,
            supplier=self.supplier,
        )

    def test_include_product_below_minimum_stock(self):
        product = self.create_product(
            "Low Stock Product",
            "LOW001",
            quantity=2,
            min_stock=5,
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        product_ids = [item["id"] for item in response.data["results"]]

        self.assertIn(product.id, product_ids)

    def test_include_product_equal_to_minimum_stock(self):
        product = self.create_product(
            "Equal Stock Product",
            "EQUAL001",
            quantity=5,
            min_stock=5,
        )

        response = self.client.get(self.url)

        product_ids = [item["id"] for item in response.data["results"]]

        self.assertIn(product.id, product_ids)

    def test_exclude_product_above_minimum_stock(self):
        product = self.create_product(
            "Healthy Stock Product",
            "HIGH001",
            quantity=10,
            min_stock=5,
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        product_ids = [item["id"] for item in response.data["results"]]

        self.assertNotIn(product.id, product_ids)

    def test_return_empty_list_when_no_products_have_low_stock(self):
        self.create_product(
            "Healthy Product",
            "HEALTHY001",
            quantity=20,
            min_stock=5,
        )

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["results"], [])
