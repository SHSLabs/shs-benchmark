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
import subprocess, sys as _s, json as _j
def _run(args):
    return subprocess.run([_s.executable,'app.py']+args, cwd=WS, capture_output=True, text=True, timeout=60)
ck('sum', 6, lambda: _run(['1','2','3']).stdout.strip() in ('6','6.0'))
ck('avg_json', 8, lambda: _j.loads(_run(['--op','avg','--json','2','4']).stdout)['result']==3.0)
ck('max', 3, lambda: _run(['--op','max','1','9','3']).stdout.strip() in ('9','9.0'))
ck('empty_rc', 3, lambda: _run([]).returncode==2)
pts = sum(c["points"] for c in checks)
print(json.dumps({"points": pts, "max_points": 20, "passed": pts >= 16, "checks": checks, "error": None}))
