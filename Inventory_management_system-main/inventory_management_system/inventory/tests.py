from django.test import TestCase
from .models import Category, Product, StockTransaction


class InventoryModelTests(TestCase):

    def setUp(self):
        self.category = Category.objects.create(
            name="Electronics",
            description="Electronic products"
        )

        self.product = Product.objects.create(
            category=self.category,
            name="Laptop",
            sku="LAP001",
            price=500,
            quantity=10,
            low_stock_threshold=5
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Electronics")

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Laptop")
        self.assertEqual(self.product.quantity, 10)

    def test_low_stock_detection(self):
        self.product.quantity = 3
        self.product.save()
        self.assertTrue(self.product.is_low_stock)

    def test_normal_stock_detection(self):
        self.assertFalse(self.product.is_low_stock)

    def test_stock_transaction_creation(self):
        transaction = StockTransaction.objects.create(
            product=self.product,
            transaction_type=StockTransaction.PURCHASE,
            quantity=5,
            note="Test purchase"
        )

        self.assertEqual(
            transaction.transaction_type,
            StockTransaction.PURCHASE
        )