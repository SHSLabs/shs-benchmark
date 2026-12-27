"""Unit tests for models, cart and report modules."""

import unittest

from models import Item
from cart import Cart, TAX_RATE
from report import receipt


class TestItem(unittest.TestCase):
    def test_defaults(self):
        item = Item("Pen", 1.5)
        self.assertEqual(item.name, "Pen")
        self.assertEqual(item.price, 1.5)
        self.assertEqual(item.qty, 1)

    def test_subtotal(self):
        self.assertEqual(Item("Pen", 1.5, 3).subtotal(), 4.5)
        self.assertEqual(Item("X", 0.1, 3).subtotal(), 0.3)
        # 2.675 is stored as 2.67499... in binary float, so round() gives 2.67
        self.assertEqual(Item("Y", 2.675, 1).subtotal(), 2.67)
        self.assertEqual(Item("Z", 1.0, 0).subtotal(), 0.0)


class TestCart(unittest.TestCase):
    def test_tax_rate(self):
        self.assertEqual(TAX_RATE, 0.07)

    def test_empty_cart(self):
        c = Cart()
        self.assertEqual(c.subtotal(), 0.0)
        self.assertEqual(c.total(), 0.0)
        self.assertEqual(c.count(), 0)

    def test_accumulation_and_count(self):
        c = Cart()
        c.add("Pen", 1.5, 2)
        c.add("Book", 4.99)
        self.assertEqual(c.subtotal(), 7.99)
        self.assertEqual(c.count(), 3)

    def test_total_with_tax(self):
        c = Cart()
        c.add("Pen", 1.5, 2)
        c.add("Book", 4.99)
        self.assertEqual(c.total(), round(7.99 * 1.07, 2))
        self.assertEqual(c.total(), 8.55)


class TestReceipt(unittest.TestCase):
    def test_line_formatting(self):
        c = Cart()
        c.add("Pen", 1.5, 2)
        c.add("Book", 4.99)
        self.assertEqual(
            receipt(c),
            ["Pen x2 = 3.00", "Book x1 = 4.99", "TOTAL 8.55"],
        )

    def test_two_decimals(self):
        c = Cart()
        c.add("Nail", 0.5, 3)
        lines = receipt(c)
        self.assertEqual(lines[0], "Nail x3 = 1.50")
        self.assertTrue(lines[-1].startswith("TOTAL "))
        self.assertRegex(lines[-1], r"TOTAL \d+\.\d{2}$")

    def test_empty_cart(self):
        self.assertEqual(receipt(Cart()), ["TOTAL 0.00"])


if __name__ == "__main__":
    unittest.main()