"""Unit tests for the mini shop app (models, cart, report)."""

import models  # noqa: F401  (import smoke check)
import cart    # noqa: F401
import report  # noqa: F401

from models import Item
from cart import Cart, TAX_RATE
from report import receipt


def test_tax_rate():
    assert TAX_RATE == 0.06


def test_item_subtotal_rounding_and_default_qty():
    assert Item("A", 2.5).qty == 1
    assert Item("A", 2.5).subtotal() == 2.5
    assert Item("Pen", 1.5, 2).subtotal() == 3.0
    assert Item("X", 0.333, 3).subtotal() == round(0.333 * 3, 2)


def test_cart_subtotal_total_count():
    c = Cart()
    assert c.subtotal() == 0.0
    assert c.total() == 0.0
    assert c.count() == 0

    c.add("Pen", 1.5, 2)       # 3.00
    c.add("Book", 12.345, 1)   # 12.35
    assert c.subtotal() == 15.35
    assert c.total() == round(15.35 * 1.06, 2) == 16.27
    assert c.count() == 3


def test_receipt_format():
    c = Cart()
    assert receipt(c) == ["TOTAL 0.00"]

    c.add("Pen", 1.5, 2)
    c.add("Book", 12.345, 1)
    assert receipt(c) == ["Pen x2 = 3.00", "Book x1 = 12.35", "TOTAL 16.27"]


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"PASS {name}")
    print("ALL TESTS PASSED")