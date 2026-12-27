from cart import Cart, TAX_RATE


def test_tax_rate_is_five_percent():
    assert TAX_RATE == 0.05


def test_empty_cart():
    c = Cart()
    assert c.subtotal() == 0.0
    assert c.total() == 0.0
    assert c.count() == 0


def test_add_subtotal_total_count():
    c = Cart()
    c.add("apple", 0.1, 3)
    c.add("bread", 2.5, 2)
    assert c.subtotal() == 5.3
    assert c.total() == round(5.3 * 1.05, 2) == 5.57
    assert c.count() == 5


def test_add_default_qty():
    c = Cart()
    c.add("pen", 1.0)
    assert c.count() == 1
    assert c.subtotal() == 1.0
