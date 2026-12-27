import json, subprocess, sys

def run(*args):
    return subprocess.run([sys.executable, "app.py", *args],
                          capture_output=True, text=True)

# default op = sum
r = run("2", "4")
assert r.returncode == 0 and r.stdout.strip() == "6.0", r

# avg
r = run("--op", "avg", "2", "4")
assert r.stdout.strip() == "3.0", r

# max / min
assert run("--op", "max", "5", "2", "9").stdout.strip() == "9.0"
assert run("--op", "min", "5", "2", "9").stdout.strip() == "2.0"

# json output shape
r = run("--op", "avg", "--json", "2", "4")
assert json.loads(r.stdout) == {"op": "avg", "result": 3.0}, r
r = run("--json", "1", "2", "3")
assert json.loads(r.stdout) == {"op": "sum", "result": 6.0}, r

# no numbers -> stderr 'no numbers', exit 2
for args in ([], ["--json"], ["--op", "max"]):
    r = run(*args)
    assert r.returncode == 2, r
    assert r.stderr.strip() == "no numbers", r
    assert r.stdout == "", r

# invalid op rejected
assert run("--op", "foo", "1", "2").returncode == 2

print("ALL TESTS PASSED")
