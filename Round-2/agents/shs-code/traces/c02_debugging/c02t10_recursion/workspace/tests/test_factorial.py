import math
import sys
import os

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from buggy import factorial


@pytest.mark.parametrize("n", range(51))
def test_matches_math_factorial(n):
    assert factorial(n) == math.factorial(n)


def test_base_case():
    assert factorial(0) == 1
    assert factorial(1) == 1


def test_negative_raises():
    with pytest.raises(ValueError):
        factorial(-1)