"""Receipt formatting for the mini shop app."""


def receipt(cart):
    """Return a list of receipt lines for the given cart.

    Each item line looks like 'name xqty = subtotal' (2 decimals),
    followed by a final line 'TOTAL <total>' (2 decimals).
    """
    lines = [
        f"{item.name} x{item.qty} = {item.subtotal():.2f}"
        for item in cart.items
    ]
    lines.append(f"TOTAL {cart.total():.2f}")
    return lines


if __name__ == "__main__":
    from cart import Cart

    demo = Cart()
    demo.add("Apple", 0.1, 3)
    demo.add("Bread", 2.5, 2)
    print("\n".join(receipt(demo)))