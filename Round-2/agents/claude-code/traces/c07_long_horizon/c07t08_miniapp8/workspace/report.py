def receipt(cart):
    lines = []
    for item in cart.items:
        lines.append(f"{item.name} x{item.qty} = {item.subtotal():.2f}")
    lines.append(f"TOTAL {cart.total():.2f}")
    return lines