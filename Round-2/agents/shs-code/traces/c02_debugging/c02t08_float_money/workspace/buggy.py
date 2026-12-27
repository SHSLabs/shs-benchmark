from decimal import Decimal, ROUND_HALF_UP


def total_price(prices):
    total = sum((Decimal(str(p)) for p in prices), Decimal("0"))
    return float(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
