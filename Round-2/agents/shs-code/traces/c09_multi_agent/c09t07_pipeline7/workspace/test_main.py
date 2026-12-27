"""Integration tests for main.run over the full pipeline."""

from main import run


def test_sample_input():
    assert run("1, 2, 3, 4") == "count=4 sum=10 max=4 min=1"


def test_empty_input():
    assert run("") == "count=0 sum=0 max=None min=None"


def test_mixed_input():
    assert run("5 -2 8") == "count=3 sum=11 max=8 min=-2"
