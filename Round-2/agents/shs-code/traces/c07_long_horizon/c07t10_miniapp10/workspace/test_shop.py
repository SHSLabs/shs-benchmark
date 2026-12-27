"""Unit tests for the shop app: models, cart, report."""

import unittest

from models import Item
from cart import Cart, TAX_RATE
from report import receipt


class TestItem(unittest.TestCase):
    def test_subtotal_rounds_to_2_decimals(self):
        self.assertEqual(Item("Pen", 1.005, 3).subtotal(), round(1.005 * 3, 2))
        self.assertEqual(Item("Pad", 19.99, 2).subtotal(), 39.98)

    def test_default_qty_is_one(self):
        item = Item("A", 2.5)
        self.assertEqual(item.qty, 1)
        self.assertEqual(item.subtotal(), 2.5)

    def test_attributes(self):
        item = Item("Book", 12.99, 4)
        self.assertEqual(item.name, "Book")
        self.assertEqual(item.price, 12.99)
        self.assertEqual(item.qty, 4)


class TestCart(unittest.TestCase):
    def test_tax_rate(self):
        self.assertEqual(TAX_RATE, 0.1)

    def test_empty_cart(self):
        c = Cart()
        self.assertEqual(c.subtotal(), 0)
        self.assertEqual(c.total(), 0)
        self.assertEqual(c.count(), 0)

    def test_subtotal_total_count(self):
        c = Cart()
        c.add("Pen", 1.50, 2)    # 3.00
        c.add("Book", 12.99, 1)  # 12.99
        self.assertEqual(c.subtotal(), 15.99)
        self.assertEqual(c.total(), round(15.99 * 1.1, 2))
        self.assertEqual(c.total(), 17.59)
        self.assertEqual(c.count(), 3)

    def test_default_qty(self):
        c = Cart()
        c.add("Solo", 5.0)
        self.assertEqual(c.count(), 1)
        self.assertEqual(c.subtotal(), 5.0)


class TestReceipt(unittest.TestCase):
    def test_receipt_lines(self):
        c = Cart()
        c.add("Pen", 1.50, 2)
        c.add("Book", 12.99, 1)
        self.assertEqual(
            receipt(c),
            ["Pen x2 = 3.00", "Book x1 = 12.99", "TOTAL 17.59"],
        )

    def test_empty_cart_receipt(self):
        self.assertEqual(receipt(Cart()), ["TOTAL 0.00"])


if __name__ == "__main__":
    unittest.main()