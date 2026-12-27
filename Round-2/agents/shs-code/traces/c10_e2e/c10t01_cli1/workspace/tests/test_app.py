"""Subprocess-based tests for app.py CLI."""

import json
import os
import subprocess
import sys
import unittest

APP = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "app.py")


def run(*args):
    return subprocess.run(
        [sys.executable, APP, *args],
        capture_output=True, text=True,
    )


class TestAppCLI(unittest.TestCase):
    def test_sum_default_op(self):
        r = run("1", "2", "3")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "6.0")

    def test_avg(self):
        r = run("--op", "avg", "2", "4")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "3.0")

    def test_max(self):
        r = run("--op", "max", "5", "2", "9")
        self.assertEqual(r.stdout.strip(), "9.0")

    def test_min(self):
        r = run("--op", "min", "5", "2", "9")
        self.assertEqual(r.stdout.strip(), "2.0")

    def test_json_output_shape(self):
        r = run("--op", "avg", "--json", "2", "4")
        self.assertEqual(r.returncode, 0)
        data = json.loads(r.stdout)
        self.assertEqual(data, {"op": "avg", "result": 3.0})

    def test_json_sum(self):
        r = run("--json", "1.5", "2.5")
        data = json.loads(r.stdout)
        self.assertEqual(data, {"op": "sum", "result": 4.0})

    def test_no_numbers_exit_2_stderr(self):
        r = run()
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stderr.strip(), "no numbers")
        self.assertEqual(r.stdout, "")

    def test_no_numbers_with_json_flag(self):
        r = run("--json")
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stderr.strip(), "no numbers")

    def test_negative_and_decimal_inputs(self):
        r = run("--op", "sum", "-1.5", "0.5")
        self.assertEqual(r.stdout.strip(), "-1.0")

    def test_invalid_op_rejected(self):
        r = run("--op", "median", "1", "2")
        self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()