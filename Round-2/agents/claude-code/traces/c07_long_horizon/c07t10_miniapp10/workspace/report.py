"""Receipt formatting."""


def receipt(cart):
    lines = [
        f"{item.name} x{item.qty} = {item.subtotal():.2f}" for item in cart.items
    ]
    lines.append(f"TOTAL {cart.total():.2f}")
    return lines