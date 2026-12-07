"""Self-written Stack implementation based on a singly linked list."""

from typing import Generic, TypeVar

T = TypeVar("T")


class _StackNode(Generic[T]):
    """Internal node for the linked-list stack."""

    __slots__ = ("next", "value")

    def __init__(self, value: T, next_node: "_StackNode[T] | None" = None):
        self.value = value
        self.next = next_node


class Stack(Generic[T]):
    """LIFO stack data structure."""

    def __init__(self) -> None:
        self._head: _StackNode[T] | None = None
        self._size: int = 0

    @classmethod
    def stack(cls) -> "Stack[T]":
        """Create and return an empty Stack."""
        return cls()

    def push(self, value: T) -> None:
        """Push an element onto the top of the stack."""
        self._head = _StackNode(value, self._head)
        self._size += 1

    def pop(self) -> T:
        """Remove and return the top element of the stack."""
        if self._head is None:
            raise IndexError("pop from empty stack")
        value = self._head.value
        self._head = self._head.next
        self._size -= 1
        return value

    def top(self) -> T:
        """Return the top element without removing it."""
        if self._head is None:
            raise IndexError("top from empty stack")
        return self._head.value

    def is_empty(self) -> bool:
        """Return True if the stack is empty."""
        return self._size == 0

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return self._size > 0


def stack() -> Stack:
    """Factory function that creates an empty Stack."""
    return Stack()