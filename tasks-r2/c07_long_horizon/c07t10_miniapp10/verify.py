import json, os, sys
WS = sys.argv[1]
checks = []
def ck(name, pts, fn):
    try:
        ok = bool(fn())
    except Exception as e:
        ok = False
    checks.append({"name": name, "points": pts if ok else 0, "max": pts, "passed": ok})
def imp(mod):
    sys.path.insert(0, WS)
    for m in list(sys.modules):
        if m == mod or m.startswith(mod + "."): del sys.modules[m]
    return __import__(mod)
def read(p):
    with open(os.path.join(WS, p)) as f: return f.read()
def exists(p): return os.path.exists(os.path.join(WS, p))
def _t():
    cart = imp('cart'); report = imp('report')
    c = cart.Cart(); c.add('apple', 30, 2); c.add('pear', 40, 1)
    return c.subtotal()==100.0 and c.total()==110.0 and c.count()==3
ck('cart_math', 8, _t)
def _r():
    cart = imp('cart'); report = imp('report')
    c = cart.Cart(); c.add('apple', 30, 2)
    txt = report.receipt(c)
    # Fixed 2026-12-27 (JD-approved): prompt says receipt 'returns lines',
    # so accept a list/tuple of lines as well as a string.
    if isinstance(txt, (list, tuple)):
        txt = '\n'.join(str(x) for x in txt)
    return 'apple x2 = 60.00' in txt and 'TOTAL' in txt
ck('receipt', 8, _r)
ck('files', 4, lambda: exists('models.py') and exists('cart.py') and exists('report.py'))
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
