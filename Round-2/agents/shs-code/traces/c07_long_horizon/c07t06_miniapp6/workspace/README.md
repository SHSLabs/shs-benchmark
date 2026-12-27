# Mini Shop App

A tiny three-module shop app.

## Modules

### `models.py`
- `Item(name, price, qty=1)` — a purchasable item.
  - `subtotal()` → `round(price * qty, 2)`

### `cart.py`
- `TAX_RATE = 6 / 100` (6%)
- `Cart`
  - `add(name, price, qty=1)` — add an item to the cart
  - `subtotal()` — sum of item subtotals (2 decimals)
  - `total()` — `round(subtotal * (1 + TAX_RATE), 2)`
  - `count()` — total quantity of items

### `report.py`
- `receipt(cart)` — returns a list of lines:
  - one per item: `'name xqty = subtotal'` (2 decimals)
  - final line: `'TOTAL <total>'` (2 decimals)

## Usage

```python
from cart import Cart
from report import receipt

c = Cart()
c.add("Pen", 1.5, 2)
c.add("Book", 12.345, 1)

print("\n".join(receipt(c)))
# Pen x2 = 3.00
# Book x1 = 12.35
# TOTAL 16.27
```

## Tests

```bash
python3 test_shop.py
```