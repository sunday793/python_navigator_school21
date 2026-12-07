"""Unit tests for Queue."""

import pytest

from src.s21_containers.queue import Queue, queue


def test_create_empty_queue():
    q1 = Queue()
    q2 = Queue.queue()
    q3 = queue()
    for q in (q1, q2, q3):
        assert q.is_empty()
        assert len(q) == 0
        assert not q


def test_push_front_back_pop():
    q = Queue.queue()
    q.push(1)
    assert q.front() == 1
    assert q.back() == 1
    assert len(q) == 1
    assert bool(q) is True

    q.push(2)
    q.push(3)
    assert q.front() == 1
    assert q.back() == 3
    assert len(q) == 3

    assert q.pop() == 1
    assert q.front() == 2
    assert q.back() == 3
    assert q.pop() == 2
    assert q.pop() == 3
    assert q.is_empty()


def test_reuse_after_empty():
    q = Queue()
    q.push(5)
    assert q.pop() == 5
    q.push(7)
    assert q.front() == 7
    assert q.back() == 7


def test_empty_queue_errors():
    q = Queue()
    with pytest.raises(IndexError):
        q.pop()
    with pytest.raises(IndexError):
        q.front()
    with pytest.raises(IndexError):
        q.back()