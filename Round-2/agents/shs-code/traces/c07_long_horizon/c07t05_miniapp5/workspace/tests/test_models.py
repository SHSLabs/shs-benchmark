from models import Item


def test_default_qty_is_one():
    item = Item("pen", 2.5)
    assert item.qty == 1
    assert item.subtotal() == 2.5


def test_subtotal_multiplies_and_rounds():
    assert Item("pen", 1.005, 2).subtotal() == 2.01
    assert Item("apple", 0.1, 3).subtotal() == 0.3


def test_subtotal_returns_number():
    # round(1*2, 2) is int 2 per spec; float prices yield floats
    assert isinstance(Item("x", 1, 2).subtotal(), (int, float))
    assert isinstance(Item("x", 1.5, 2).subtotal(), float)
