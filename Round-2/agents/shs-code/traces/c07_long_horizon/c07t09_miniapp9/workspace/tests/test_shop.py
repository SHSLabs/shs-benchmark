"""Tests for the mini shop app (models, cart, report)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cart import Cart, TAX_RATE
from models import Item
from report import receipt


def test_tax_rate():
    assert TAX_RATE == 0.09


def test_item_subtotal_rounding():
    assert Item("Pen", 1.005, 1).subtotal() == round(1.005, 2)
    assert Item("Apple", 0.1, 3).subtotal() == 0.3
    assert Item("Bread", 2.5, 2).subtotal() == 5.0
    assert Item("Default", 4.0).subtotal() == 4.0  # qty defaults to 1


def test_empty_cart():
    c = Cart()
    assert c.subtotal() == 0.0
    assert c.total() == 0.0
    assert c.count() == 0
    assert receipt(c) == ["TOTAL 0.00"]


def test_cart_subtotal_total_count():
    c = Cart()
    c.add("Apple", 0.1, 3)
    c.add("Bread", 2.5, 2)
    assert c.subtotal() == 5.3
    assert c.total() == round(5.3 * 1.09, 2) == 5.78
    assert c.count() == 5


def test_cart_default_qty():
    c = Cart()
    c.add("Mug", 7.5)
    assert c.count() == 1
    assert c.subtotal() == 7.5


def test_receipt_formatting():
    c = Cart()
    c.add("Apple", 0.1, 3)
    c.add("Bread", 2.5, 2)
    lines = receipt(c)
    assert lines == ["Apple x3 = 0.30", "Bread x2 = 5.00", "TOTAL 5.78"]
    assert lines[-1].startswith("TOTAL ")


if __name__ == "__main__":
    fns = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for fn in fns:
        fn()
        print(f"PASS {fn.__name__}")
    print(f"{len(fns)} tests passed")