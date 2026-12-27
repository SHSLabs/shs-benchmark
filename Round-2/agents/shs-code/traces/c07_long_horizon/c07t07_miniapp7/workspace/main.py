"""Smoke entry point exercising models, cart and report end to end."""

from cart import Cart
from report import receipt


def main():
    cart = Cart()
    cart.add("Pen", 1.5, 2)
    cart.add("Book", 4.99)
    cart.add("Nail", 0.05, 10)

    print("Receipt:")
    for line in receipt(cart):
        print(line)
    print(f"Items in cart: {cart.count()}")


if __name__ == "__main__":
    main()