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
m = imp('bank')
ck('imports', 4, lambda: True)
def _t():
    a=m.Account(); b=m.Account(); a.deposit(100); a.transfer(b,40); return a.balance()==60 and b.balance()==40
ck('transfer',8,_t)
def _t2():
    a=m.Account(); a.deposit(10)
    try: a.withdraw(20); return False
    except ValueError: return a.balance()==10
ck('insufficient',8,_t2)
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
