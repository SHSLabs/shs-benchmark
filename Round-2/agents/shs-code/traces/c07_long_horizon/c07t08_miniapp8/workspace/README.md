# Mini Shop App

A tiny Python shop app with three modules.

## Modules

### `models.py`
- `Item(name, price, qty=1)` — a purchasable item.
  - `subtotal()` — `round(price * qty, 2)`.

### `cart.py`
- `TAX_RATE = 8 / 100` (8%).
- `Cart`
  - `add(name, price, qty=1)` — add an item.
  - `subtotal()` — sum of line subtotals (2 decimals).
  - `total()` — `round(subtotal * (1 + TAX_RATE), 2)`.
  - `count()` — total quantity of items.

### `report.py`
- `receipt(cart)` — returns receipt lines:
  - one line per item: `name xqty = subtotal` (2 decimals)
  - final line: `TOTAL <total>` (2 decimals)

## Usage

```python
from cart import Cart
from report import receipt

c = Cart()
c.add("pen", 1.5, 3)
c.add("book", 12.345, 2)

print("\n".join(receipt(c)))
```

Sample output:

```
pen x3 = 4.50
book x2 = 24.69
TOTAL 31.53
```

## Tests

```bash
python3 tests/test_shop.py
```