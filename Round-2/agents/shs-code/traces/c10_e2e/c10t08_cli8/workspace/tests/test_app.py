"""Tests for app.py CLI behavior."""

import json
import os
import subprocess
import sys
import unittest

APP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app.py")


def run_cli(*args):
    return subprocess.run(
        [sys.executable, APP, *args],
        capture_output=True,
        text=True,
    )


class TestAppCLI(unittest.TestCase):
    def test_default_op_is_sum(self):
        r = run_cli("1", "2", "3")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "6.0")

    def test_op_sum(self):
        r = run_cli("--op", "sum", "1.5", "2")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "3.5")

    def test_op_avg(self):
        r = run_cli("--op", "avg", "2", "4")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "3.0")

    def test_op_max(self):
        r = run_cli("--op", "max", "5", "2", "9")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "9.0")

    def test_op_min(self):
        r = run_cli("--op", "min", "5", "2", "9")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "2.0")

    def test_json_output_shape(self):
        r = run_cli("--op", "avg", "--json", "2", "4")
        self.assertEqual(r.returncode, 0)
        data = json.loads(r.stdout)
        self.assertEqual(data, {"op": "avg", "result": 3.0})

    def test_json_output_sum_default(self):
        r = run_cli("--json", "1", "2")
        self.assertEqual(r.returncode, 0)
        data = json.loads(r.stdout)
        self.assertEqual(data, {"op": "sum", "result": 3.0})

    def test_no_numbers_exits_2_with_stderr_message(self):
        r = run_cli()
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stdout, "")
        self.assertEqual(r.stderr.strip(), "no numbers")

    def test_no_numbers_with_json_flag_still_exits_2(self):
        r = run_cli("--json")
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stderr.strip(), "no numbers")

    def test_invalid_op_rejected(self):
        r = run_cli("--op", "median", "1", "2")
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()