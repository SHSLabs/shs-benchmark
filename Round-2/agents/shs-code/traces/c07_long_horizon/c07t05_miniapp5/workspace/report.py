"""Receipt formatting for a Cart."""


def receipt(cart):
    """Return a list of receipt lines for the given cart.

    Each item line has the form 'name xqty = subtotal' (2 decimals),
    followed by a final line 'TOTAL <total>' (2 decimals).
    """
    lines = [
        f"{item.name} x{item.qty} = {item.subtotal():.2f}"
        for item in cart.items
    ]
    lines.append(f"TOTAL {cart.total():.2f}")
    return lines
