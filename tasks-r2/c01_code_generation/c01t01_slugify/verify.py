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
m = imp('solution')
ck('exists', 4, lambda: hasattr(m, 'slugify'))
ck('case1', 4, lambda: m.slugify('Hello World!') == 'hello-world')
ck('case2', 4, lambda: m.slugify('  A--B__c  ') == 'a-b-c')
ck('case3', 4, lambda: m.slugify('!!!') == '')
ck('case4', 4, lambda: m.slugify('SHS Code 4.4.1') == 'shs-code-4-4-1')
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
