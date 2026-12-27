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
import subprocess
def _git(*a):
    return subprocess.run(['git']+list(a), cwd=WS, capture_output=True, text=True).stdout
ck('is_repo', 4, lambda: exists('.git'))
ck('file_0', 4, lambda: exists('app.py') and "def greet():\n    return 'hi'" in read('app.py'))
ck('commit_msg', 6, lambda: 'Fix greet' in _git('log','--format=%s'))
ck('clean_tree', 6, lambda: _git('status','--porcelain').strip()=='')
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
