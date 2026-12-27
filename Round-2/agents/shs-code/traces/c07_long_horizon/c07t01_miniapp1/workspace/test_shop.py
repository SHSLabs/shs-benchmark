"""Integration smoke test for the mini shop app (models, cart, report)."""

from models import Item
from cart import Cart, TAX_RATE
from report import receipt


def test_item_subtotal():
    assert Item("pen", 1.5, 3).subtotal() == 4.5
    assert Item("x", 0.1).subtotal() == 0.1  # default qty=1


def test_tax_rate():
    assert TAX_RATE == 0.01


def test_empty_cart():
    c = Cart()
    assert c.subtotal() == 0
    assert c.total() == 0
    assert c.count() == 0
    assert receipt(c) == ["TOTAL 0.00"]


def test_cart_and_receipt():
    c = Cart()
    c.add("pen", 1.5, 3)    # 4.50
    c.add("apple", 0.1, 2)  # 0.20
    assert c.subtotal() == 4.7
    assert c.total() == 4.75
    assert c.count() == 5
    assert receipt(c) == ["pen x3 = 4.50", "apple x2 = 0.20", "TOTAL 4.75"]


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"PASS {name}")
    print("ALL SMOKE TESTS PASSED")
