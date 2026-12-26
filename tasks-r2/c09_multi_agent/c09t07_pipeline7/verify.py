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
ck('plan', 4, lambda: exists('PLAN.md') and 'parser' in read('PLAN.md'))
def _t():
    main = imp('main')
    return main.run('1, 2, 3, 4') == 'count=4 sum=10 max=4 min=1'
ck('pipeline', 10, _t)
def _e():
    main = imp('main')
    return main.run('') == 'count=0 sum=0 max=None min=None'
ck('empty', 6, _e)
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
