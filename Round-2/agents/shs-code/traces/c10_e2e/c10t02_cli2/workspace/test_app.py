#!/usr/bin/env python3
"""Automated tests for app.py CLI."""

import json
import subprocess
import sys
import unittest

APP = ["python3", "app.py"]


def run(*args):
    return subprocess.run(APP + list(args), capture_output=True, text=True)


class TestAppCLI(unittest.TestCase):
    def test_default_op_is_sum(self):
        r = run("1", "2", "3")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "6")

    def test_op_avg(self):
        r = run("--op", "avg", "2", "4")
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "3")

    def test_op_max(self):
        r = run("--op", "max", "5", "2", "9")
        self.assertEqual(r.stdout.strip(), "9")

    def test_op_min(self):
        r = run("--op", "min", "5", "2", "9")
        self.assertEqual(r.stdout.strip(), "2")

    def test_json_shape(self):
        r = run("--op", "avg", "--json", "2", "4")
        self.assertEqual(r.returncode, 0)
        data = json.loads(r.stdout)
        self.assertEqual(data, {"op": "avg", "result": 3})

    def test_json_default_op(self):
        r = run("--json", "1", "2")
        data = json.loads(r.stdout)
        self.assertEqual(data, {"op": "sum", "result": 3})

    def test_no_numbers_exit_2_stderr(self):
        r = run()
        self.assertEqual(r.returncode, 2)
        self.assertEqual(r.stderr.strip(), "no numbers")
        self.assertEqual(r.stdout, "")

    def test_float_precision(self):
        r = run("--op", "avg", "0.1", "0.2")
        self.assertEqual(r.stdout.strip(), "0.15")

    def test_single_value(self):
        r = run("5")
        self.assertEqual(r.stdout.strip(), "5")

    def test_invalid_number_exit_2(self):
        r = run("abc")
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()