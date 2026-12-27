"""Tests for the mini shop app: models, cart, report."""

from models import Item
from cart import Cart, TAX_RATE
from report import receipt


def test_item_subtotal():
    assert Item("pen", 1.5, 3).subtotal() == 4.5
    assert Item("x", 0.1).qty == 1
    assert Item("x", 0.1).subtotal() == 0.1


def test_tax_rate():
    assert TAX_RATE == 0.02


def test_empty_cart():
    c = Cart()
    assert c.subtotal() == 0.0
    assert c.total() == 0.0
    assert c.count() == 0


def test_cart_totals_and_count():
    c = Cart()
    c.add("pen", 1.5, 3)      # 4.50
    c.add("book", 2.675, 2)   # 5.35
    assert c.subtotal() == 9.85
    assert c.total() == 10.05
    assert c.count() == 5


def test_receipt_formatting():
    c = Cart()
    c.add("pen", 1.5, 3)
    c.add("book", 2.675, 2)
    assert receipt(c) == ["pen x3 = 4.50", "book x2 = 5.35", "TOTAL 10.05"]


def test_receipt_empty_cart():
    assert receipt(Cart()) == ["TOTAL 0.00"]


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"PASS {name}")
    print("ALL TESTS PASSED")
