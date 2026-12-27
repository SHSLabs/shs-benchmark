"""Tests for stack2.Stack — covers push, pop, peek and edge cases."""

import pytest

from stack2 import Stack


# ---------------------------------------------------------------- push

class TestPush:
    def test_push_single(self):
        s = Stack()
        s.push(1)
        assert s.peek() == 1

    def test_push_multiple_preserves_order(self):
        s = Stack()
        for x in (1, 2, 3):
            s.push(x)
        assert s.peek() == 3

    def test_push_returns_none(self):
        s = Stack()
        assert s.push(10) is None

    def test_push_accepts_various_types(self):
        s = Stack()
        items = [0, "a", None, 3.5, (1, 2), {"k": "v"}]
        for item in items:
            s.push(item)
        # pop back and compare in LIFO order
        for item in reversed(items):
            assert s.pop() == item

    def test_push_falsy_values_are_stored(self):
        s = Stack()
        s.push(0)
        s.push(False)
        s.push("")
        assert s.pop() == ""
        assert s.pop() is False
        assert s.pop() == 0
        assert s.pop() is None  # stack now empty


# ----------------------------------------------------------------- pop

class TestPop:
    def test_pop_lifo_order(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_pop_empty_returns_none(self):
        s = Stack()
        assert s.pop() is None

    def test_pop_after_emptying_returns_none(self):
        s = Stack()
        s.push("x")
        assert s.pop() == "x"
        assert s.pop() is None

    def test_pop_none_value_is_indistinguishable_from_empty(self):
        # Documented behaviour: pop() returns None both when empty and
        # when the top element is None.
        s = Stack()
        s.push(None)
        assert s.pop() is None
        assert s.pop() is None


# ---------------------------------------------------------------- peek

class TestPeek:
    def test_peek_does_not_remove(self):
        s = Stack()
        s.push(42)
        assert s.peek() == 42
        assert s.peek() == 42
        assert s.pop() == 42

    def test_peek_empty_returns_none(self):
        s = Stack()
        assert s.peek() is None

    def test_peek_reflects_latest_push(self):
        s = Stack()
        s.push(1)
        assert s.peek() == 1
        s.push(2)
        assert s.peek() == 2


# ------------------------------------------------------- integration

class TestStackIntegration:
    def test_independent_instances(self):
        a, b = Stack(), Stack()
        a.push(1)
        assert b.peek() is None
        assert b.pop() is None

    def test_push_pop_cycle_reuses_stack(self):
        s = Stack()
        for i in range(5):
            s.push(i)
            assert s.peek() == i
        for i in reversed(range(5)):
            assert s.pop() == i
        assert s.pop() is None
        assert s.peek() is None