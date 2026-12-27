import json
import subprocess
import sys
from pathlib import Path

APP = str(Path(__file__).resolve().parent.parent / "app.py")


def run(*args):
    return subprocess.run([sys.executable, APP, *args],
                          capture_output=True, text=True)


def test_sum_default():
    r = run("1", "2", "3")
    assert r.returncode == 0
    assert r.stdout.strip() == "6.0"


def test_avg():
    r = run("--op", "avg", "2", "4")
    assert r.returncode == 0
    assert r.stdout.strip() == "3.0"


def test_max():
    r = run("--op", "max", "5", "2", "9")
    assert r.stdout.strip() == "9.0"


def test_min():
    r = run("--op", "min", "5", "2", "9")
    assert r.stdout.strip() == "2.0"


def test_json_output():
    r = run("--op", "avg", "--json", "2", "4")
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert data == {"op": "avg", "result": 3.0}


def test_json_default_op():
    r = run("--json", "1", "2")
    data = json.loads(r.stdout)
    assert data == {"op": "sum", "result": 3.0}


def test_no_numbers_exit_2():
    r = run()
    assert r.returncode == 2
    assert r.stderr.strip() == "no numbers"


def test_single_number():
    r = run("7")
    assert r.stdout.strip() == "7.0"


def test_negative_and_float_inputs():
    r = run("--op", "sum", "-1.5", "2.5")
    assert r.stdout.strip() == "1.0"


def test_invalid_op_rejected():
    r = run("--op", "median", "1", "2")
    assert r.returncode != 0