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
import subprocess, sys as _s
ck('test_file_exists', 4, lambda: exists('test_geo.py'))
def _run():
    sys.path.insert(0, WS)
    t = imp('test_geo')
    fns = [getattr(t,n) for n in dir(t) if n.startswith('test_')]
    if len(fns) < 1: return False
    for f in fns: f()
    return True
ck('tests_pass', 8, _run)
def _covers():
    src = read('test_geo.py')
    return all((x in src) for x in ['circle_area', 'rect_area', 'square_perimeter']) and src.count('def test_')>=1
ck('coverage', 8, _covers)
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
