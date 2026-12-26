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
m = imp('counter')
ck('imports', 4, lambda: True)
def _t():
    c=m.Counter()
    for w in ['b','a','b','c','a','b']: c.add(w)
    return c.most_common(2)==[('b',3),('a',2)]
ck('most_common',10,_t)
ck('tie',6,lambda: (lambda c:(c.add('z'),c.add('y'),c.most_common(2))[2])(m.Counter())==[('y',1),('z',1)])
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
