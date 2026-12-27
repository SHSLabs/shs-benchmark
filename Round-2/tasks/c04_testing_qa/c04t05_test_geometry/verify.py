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
    # Fixed 2026-12-27 (JD-approved): run the agent's pytest file with
    # real pytest so class-based tests and `import pytest` work.
    # The old verifier imported the file and only ran top-level
    # test_* functions in an env without pytest, capping idiomatic
    # pytest files at 12/20.
    import subprocess
    r = subprocess.run([sys.executable, '-m', 'pytest', '-q', '-p', 'no:cacheprovider', 'test_geo.py'], cwd=WS, capture_output=True, text=True, timeout=180)
    return r.returncode == 0
ck('tests_pass', 8, _run)
def _covers():
    src = read('test_geo.py')
    return all((x in src) for x in ['circle_area', 'rect_area', 'square_perimeter']) and src.count('def test_')>=1
ck('coverage', 8, _covers)
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
