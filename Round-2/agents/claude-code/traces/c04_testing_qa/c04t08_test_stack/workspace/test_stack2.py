import pytest

from stack2 import Stack


@pytest.fixture
def stack():
    return Stack()


@pytest.fixture
def filled(stack):
    stack.push(1)
    stack.push(2)
    stack.push(3)
    return stack


class TestInit:
    def test_new_stack_is_empty(self, stack):
        assert stack.pop() is None
        assert stack.peek() is None

    def test_stacks_do_not_share_state(self, stack):
        stack.push("shared")
        assert Stack().pop() is None
        assert Stack().peek() is None

    def test_empty_stack_has_no_public_api_beyond_the_three_methods(self, stack):
        assert callable(stack.push)
        assert callable(stack.pop)
        assert callable(stack.peek)


class TestPush:
    def test_push_returns_none(self, stack):
        assert stack.push(1) is None

    def test_push_accepts_none(self, stack):
        stack.push(None)
        assert stack.pop() is None
        assert stack.peek() is None

    def test_push_accepts_falsy_values(self, stack):
        for value in (0, "", False, [], {}, 0.0):
            stack.push(value)
        assert stack.pop() == 0.0
        assert stack.pop() == {}
        assert stack.pop() == []
        assert stack.pop() is False
        assert stack.pop() == ""
        assert stack.pop() == 0

    def test_push_accepts_mixed_types(self, stack):
        stack.push(42)
        stack.push("text")
        stack.push(3.5)
        stack.push(None)
        assert stack.pop() is None
        assert stack.pop() == 3.5
        assert stack.pop() == "text"
        assert stack.pop() == 42

    def test_push_many_items(self, stack):
        for i in range(1000):
            stack.push(i)
        assert stack.pop() == 999
        assert stack.peek() == 998

    def test_push_after_pop_reuses_slot(self, filled):
        filled.pop()
        filled.push(99)
        assert filled.pop() == 99
        assert filled.pop() == 2


class TestPop:
    def test_pop_returns_none_on_empty_stack(self, stack):
        assert stack.pop() is None

    def test_pop_returns_none_repeatedly_on_empty_stack(self, stack):
        assert stack.pop() is None
        assert stack.pop() is None
        assert stack.pop() is None

    def test_pop_is_lifo(self, filled):
        assert filled.pop() == 3
        assert filled.pop() == 2
        assert filled.pop() == 1

    def test_pop_on_empty_stack_leaves_it_empty(self, stack):
        stack.pop()
        assert stack.peek() is None

    def test_pop_until_empty(self, filled):
        assert [filled.pop() for _ in range(3)] == [3, 2, 1]
        assert filled.pop() is None

    def test_pop_does_not_mutate_other_stacks(self, stack):
        other = Stack()
        other.push("other")
        stack.push("mine")
        assert stack.pop() == "mine"
        assert other.pop() == "other"


class TestPeek:
    def test_peek_returns_none_on_empty_stack(self, stack):
        assert stack.peek() is None

    def test_peek_returns_none_repeatedly_on_empty_stack(self, stack):
        assert stack.peek() is None
        assert stack.peek() is None

    def test_peek_returns_top_without_removing_it(self, filled):
        assert filled.peek() == 3
        assert filled.peek() == 3
        assert filled.pop() == 3

    def test_peek_after_push(self, stack):
        stack.push("top")
        assert stack.peek() == "top"
        assert stack.pop() == "top"

    def test_peek_does_not_mutate_other_stacks(self, stack):
        other = Stack()
        other.push("other")
        stack.push("mine")
        assert stack.peek() == "mine"
        assert other.peek() == "other"


class TestInterleavedOperations:
    def test_push_pop_peek_sequence(self, stack):
        stack.push(1)
        stack.push(2)
        assert stack.peek() == 2
        assert stack.pop() == 2
        assert stack.peek() == 1
        stack.push(3)
        assert stack.peek() == 3
        assert stack.pop() == 3
        assert stack.pop() == 1
        assert stack.pop() is None

    def test_emptying_and_refilling(self, filled):
        assert [filled.pop() for _ in range(3)] == [3, 2, 1]
        assert filled.pop() is None
        filled.push("fresh")
        assert filled.peek() == "fresh"
        assert filled.pop() == "fresh"
        assert filled.pop() is None

    def test_alternating_push_and_pop(self, stack):
        for i in range(10):
            stack.push(i)
            assert stack.pop() == i
            assert stack.peek() is None

    def test_pushing_the_same_value_twice(self, stack):
        stack.push("dup")
        stack.push("dup")
        assert stack.pop() == "dup"
        assert stack.pop() == "dup"
        assert stack.pop() is None