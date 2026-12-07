"""Unit tests for Stack."""

import pytest

from src.s21_containers.stack import Stack, stack


def test_create_empty_stack():
    s1 = Stack()
    s2 = Stack.stack()
    s3 = stack()
    for s in (s1, s2, s3):
        assert s.is_empty()
        assert len(s) == 0
        assert not s


def test_push_top_pop():
    s = Stack.stack()
    s.push(10)
    assert s.top() == 10
    assert len(s) == 1
    assert bool(s) is True

    s.push(20)
    s.push(30)
    assert s.top() == 30
    assert len(s) == 3

    assert s.pop() == 30
    assert s.top() == 20
    assert s.pop() == 20
    assert s.pop() == 10
    assert s.is_empty()


def test_empty_stack_errors():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.top()