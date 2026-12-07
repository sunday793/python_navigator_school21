"""Self-written Queue implementation based on a singly linked list."""

from typing import Generic, TypeVar

T = TypeVar("T")


class _QueueNode(Generic[T]):
    """Internal node for the linked-list queue."""

    __slots__ = ("next", "value")

    def __init__(self, value: T, next_node: "_QueueNode[T] | None" = None):
        self.value = value
        self.next = next_node


class Queue(Generic[T]):
    """FIFO queue data structure."""

    def __init__(self) -> None:
        self._head: _QueueNode[T] | None = None
        self._tail: _QueueNode[T] | None = None
        self._size: int = 0

    @classmethod
    def queue(cls) -> "Queue[T]":
        """Create and return an empty Queue."""
        return cls()

    def push(self, value: T) -> None:
        """Add an element to the back of the queue."""
        node = _QueueNode(value)
        if self._tail is None:
            self._head = node
            self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def pop(self) -> T:
        """Remove and return the front element of the queue."""
        if self._head is None:
            raise IndexError("pop from empty queue")
        value = self._head.value
        self._head = self._head.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return value

    def front(self) -> T:
        """Return the first element without removing it."""
        if self._head is None:
            raise IndexError("front from empty queue")
        return self._head.value

    def back(self) -> T:
        """Return the last element without removing it."""
        if self._tail is None:
            raise IndexError("back from empty queue")
        return self._tail.value

    def is_empty(self) -> bool:
        """Return True if the queue is empty."""
        return self._size == 0

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return self._size > 0


def queue() -> Queue:
    """Factory function that creates an empty Queue."""
    return Queue()