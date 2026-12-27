"""Tests for the mini shop app: models, cart, report."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import Item
from cart import Cart, TAX_RATE
from report import receipt


def test_tax_rate():
    assert TAX_RATE == 0.08


def test_item_subtotal():
    assert Item("pen", 1.5, 3).subtotal() == 4.5
    assert Item("pen", 1.2345, 1).subtotal() == 1.23  # rounds to 2 decimals
    assert Item("pen", 2.675, 1).subtotal() == round(2.675, 2)  # spec: plain round()
    assert Item("solo", 2.5).subtotal() == 2.5  # default qty=1


def test_cart_subtotal_total_count():
    c = Cart()
    c.add("pen", 1.5, 3)       # 4.50
    c.add("book", 12.345, 2)   # 24.69
    assert c.subtotal() == 29.19
    assert c.total() == round(29.19 * 1.08, 2)
    assert c.count() == 5


def test_cart_empty():
    c = Cart()
    assert c.subtotal() == 0
    assert c.total() == 0
    assert c.count() == 0


def test_receipt_formatting():
    c = Cart()
    c.add("pen", 1.5, 3)
    c.add("book", 12.345, 2)
    lines = receipt(c)
    assert lines[0] == "pen x3 = 4.50"
    assert lines[1] == "book x2 = 24.69"
    assert lines[-1] == f"TOTAL {c.total():.2f}"
    assert len(lines) == 3


def test_receipt_empty_cart():
    assert receipt(Cart()) == ["TOTAL 0.00"]


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"{len(fns)} tests passed")