def receipt(cart):
    lines = [
        "{} x{} = {:.2f}".format(item.name, item.qty, item.subtotal())
        for item in cart.items
    ]
    lines.append("TOTAL {:.2f}".format(cart.total()))
    return lines