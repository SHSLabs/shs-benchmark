# Mini Shop App

A tiny shop app with three modules:

## Modules

### `models.py`
`Item(name, price, qty=1)` — a single purchasable item.
- `subtotal()` → `round(price * qty, 2)`

### `cart.py`
`TAX_RATE = 5 / 100` and `Cart`:
- `add(name, price, qty=1)` — add an item to the cart
- `subtotal()` — sum of item subtotals (2 decimals)
- `total()` — `round(subtotal * (1 + TAX_RATE), 2)`
- `count()` — total quantity of items

### `report.py`
`receipt(cart)` — returns receipt lines:
- one line per item: `'name xqty = subtotal'` (2 decimals)
- final line: `'TOTAL <total>'` (2 decimals)

## Usage

```python
from cart import Cart
from report import receipt

c = Cart()
c.add("apple", 0.1, 3)
c.add("bread", 2.5, 2)

print("\n".join(receipt(c)))
```

Sample receipt:

```
apple x3 = 0.30
bread x2 = 5.00
TOTAL 5.57
```

## Tests

Tests live in `tests/` (pytest-compatible; `conftest.py` makes the project
root importable):

```bash
python3 -m pytest tests/ -q
```
