from decimal import Decimal, ROUND_HALF_UP


class Cart:
    def __init__(self):
        self._items = []
        self._discount_factor = Decimal("1")  # multiplicative stacking factor

    def add(self, price):
        self._items.append(price)

    def apply_discount(self, percent):
        """Reduce the total by `percent` (0-100) for subsequent total() calls.

        Multiple discounts stack multiplicatively: applying 10% then 20%
        leaves 0.9 * 0.8 = 0.72 of the original total.
        Raises ValueError for percents outside [0, 100] or non-numeric input.
        """
        if isinstance(percent, bool) or not isinstance(percent, (int, float, Decimal, str)):
            raise ValueError("percent must be a number between 0 and 100")
        try:
            p = Decimal(str(percent))
        except Exception:
            raise ValueError("percent must be a number between 0 and 100")
        if not p.is_finite() or p < 0 or p > 100:
            raise ValueError("percent must be between 0 and 100")
        self._discount_factor *= (Decimal("1") - p / Decimal("100"))

    def total(self):
        total = sum((Decimal(str(p)) for p in self._items), Decimal("0"))
        total *= self._discount_factor
        return float(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
