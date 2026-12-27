from cart import Cart
from report import receipt


def test_receipt_line_formatting():
    c = Cart()
    c.add("apple", 0.1, 3)
    c.add("bread", 2.5, 2)
    assert receipt(c) == [
        "apple x3 = 0.30",
        "bread x2 = 5.00",
        "TOTAL 5.57",
    ]


def test_receipt_empty_cart():
    assert receipt(Cart()) == ["TOTAL 0.00"]
