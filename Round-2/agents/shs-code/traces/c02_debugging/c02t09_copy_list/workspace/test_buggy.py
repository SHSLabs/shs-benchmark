from buggy import doubled


def test_doubled_values():
    assert doubled([1, 2, 3]) == [2, 4, 6]
    assert doubled([]) == []
    assert doubled([-1, 0, 2.5]) == [-2, 0, 5.0]


def test_doubled_does_not_mutate_input():
    orig = [1, 2, 3]
    result = doubled(orig)
    assert orig == [1, 2, 3]
    assert result is not orig


if __name__ == "__main__":
    test_doubled_values()
    test_doubled_does_not_mutate_input()
    print("ALL TESTS PASS")