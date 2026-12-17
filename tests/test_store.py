import unittest
from decimal import Decimal

from online_store import services as shop
from online_store.models import Product


class StoreTests(unittest.TestCase):
    def setUp(self) -> None:
        self.mouse = Product("Миша", "Техніка", Decimal("450.50"), 4)
        self.keys = Product("Клавіатура", "Техніка", Decimal("1200"), 1)
        self.mat = Product("Килимок", "Аксесуари", Decimal("150"), 3)
        self.items = [self.mouse, self.keys, self.mat]

    def test_add(self) -> None:
        items = []
        shop.add_product(items, self.mouse)
        self.assertEqual(items, [self.mouse])

    def test_value(self) -> None:
        self.assertEqual(shop.stock_value(self.items), Decimal("3452.00"))

    def test_search(self) -> None:
        self.assertEqual(shop.search(self.items, " МИШ "), [self.mouse])
        self.assertEqual(shop.search(self.items, "принтер"), [])

    def test_category(self) -> None:
        result = shop.by_category(self.items, "техніка")
        self.assertEqual(result, [self.mouse, self.keys])

    def test_price(self) -> None:
        self.assertIs(shop.most_expensive(self.items), self.keys)

    def test_empty(self) -> None:
        self.assertIsNone(shop.most_expensive([]))
        self.assertEqual(shop.stock_value([]), 0)

    def test_invalid(self) -> None:
        for price, count in [("-1", 2), ("0.005", 1), ("2", -1)]:
            with self.assertRaises(ValueError):
                Product("Товар", "Інше", Decimal(price), count)

    def test_zero(self) -> None:
        item = Product("Товар", "Інше", Decimal("100"), 0)
        self.assertEqual(shop.stock_value([item]), 0)
