def receipt(cart):
    lines=[f'{i.name} x{i.qty} = {i.subtotal():.2f}' for i in cart.items]
    lines.append(f'TOTAL {cart.total():.2f}')
    return '\n'.join(lines)
