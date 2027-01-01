"""Array-based Stack for the Catan project.

Used for the shuffled 25-card Development Card deck (draw from the top,
cards are never returned).
"""

from __future__ import annotations

from typing import Any, Optional


class Stack:
    """Array-backed LIFO stack.

    Args:
        capacity: initial capacity of the backing array.
        max_capacity: optional hard limit; pushes beyond it raise OverflowError.
            When ``None`` the stack grows geometrically (doubling).
    """

    def __init__(self, capacity: int = 8, max_capacity: Optional[int] = None) -> None:
        """Time: O(1). Space: O(capacity)."""
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        if max_capacity is not None:
            if max_capacity < 1:
                raise ValueError("max_capacity must be at least 1")
            if capacity > max_capacity:
                capacity = max_capacity
        self._capacity: int = capacity
        self._max_capacity: Optional[int] = max_capacity
        self._data: list = [None] * capacity
        self._top: int = 0

    def push(self, item: Any) -> None:
        """Time: amortized O(1), worst case O(n) when growing. Space: O(1) amortized."""
        if self._max_capacity is not None and self._top >= self._max_capacity:
            raise OverflowError("stack max capacity exceeded")
        if self._top == self._capacity:
            self._capacity *= 2
            new_data: list = [None] * self._capacity
            for i in range(self._top):
                new_data[i] = self._data[i]
            self._data = new_data
        self._data[self._top] = item
        self._top += 1

    def pop(self) -> Any:
        """Time: O(1). Space: O(1)."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        self._top -= 1
        value = self._data[self._top]
        self._data[self._top] = None
        return value

    def peek(self) -> Any:
        """Time: O(1). Space: O(1)."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data[self._top - 1]

    def is_empty(self) -> bool:
        """Time: O(1). Space: O(1)."""
        return self._top == 0

    def size(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._top

    def __len__(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._top

    def __repr__(self) -> str:
        """Time: O(1). Space: O(1)."""
        return f"Stack(size={self._top}, capacity={self._capacity})"
