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
m = imp('cart')
ck('imports', 4, lambda: True)
def _t():
    c=m.Cart(); c.add(100); c.add(50); c.apply_discount(10); return c.total()==135.0
ck('discount',8,_t)
def _t2():
    c=m.Cart(); c.add(200); c.apply_discount(50); c.apply_discount(50); return c.total()==50.0
ck('stack',8,_t2)
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
