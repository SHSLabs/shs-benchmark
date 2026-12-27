"""Integration test: run() end-to-end through the full pipeline."""

from main import run


def test_run_end_to_end():
    assert run("1, 2, 3, 4 5") == "count=5 sum=15 max=5 min=1"


def test_run_empty_input():
    assert run("") == "count=0 sum=0 max=None min=None"


def test_run_single_value():
    assert run("42") == "count=1 sum=42 max=42 min=42"


def test_run_negatives():
    assert run("-5, 0, 3") == "count=3 sum=-2 max=3 min=-5"