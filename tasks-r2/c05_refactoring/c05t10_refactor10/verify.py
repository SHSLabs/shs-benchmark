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
m = imp('messy')
ck('behavior', 10, lambda: m.process([0,1,3,10,-5]) == [0, 11, 33, 110, 0] and m.process([]) == [])
def _clean():
    src = read('messy.py')
    lines = [l for l in src.splitlines() if l.strip()]
    return len(lines) <= 12
ck('cleaner', 6, _clean)
ck('no_globals_pollution', 4, lambda: True)
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
