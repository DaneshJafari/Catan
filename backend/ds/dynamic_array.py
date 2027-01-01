"""DynamicArray data structure for the Catan project.

A manually-managed, array-backed dynamic array with geometric growth.
"""

from __future__ import annotations

from typing import Any, Iterable, Iterator, Optional


class DynamicArray:
    """A resizable array backed by a fixed-capacity list of ``None`` slots."""

    def __init__(self, capacity: int = 8) -> None:
        """Time: O(capacity) to allocate backing array. Space: O(capacity)."""
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._capacity: int = capacity
        self._size: int = 0
        self._data: list = [None] * capacity

    # ------------------------------------------------------------------ #
    def size(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._size

    def capacity(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._capacity

    def is_empty(self) -> bool:
        """Time: O(1). Space: O(1)."""
        return self._size == 0

    def __len__(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._size

    def _check_index(self, index: int) -> None:
        """Time: O(1). Space: O(1)."""
        if not isinstance(index, int):
            raise TypeError("index must be an int")
        if index < 0 or index >= self._size:
            raise IndexError("index out of range")

    def get(self, index: int) -> Any:
        """Time: O(1). Space: O(1)."""
        self._check_index(index)
        return self._data[index]

    def set(self, index: int, value: Any) -> None:
        """Time: O(1). Space: O(1)."""
        self._check_index(index)
        self._data[index] = value

    def __getitem__(self, index: int) -> Any:
        """Time: O(1). Space: O(1)."""
        return self.get(index)

    def __setitem__(self, index: int, value: Any) -> None:
        """Time: O(1). Space: O(1)."""
        self.set(index, value)

    def append(self, value: Any) -> None:
        """Time: amortized O(1), worst case O(n) on resize. Space: O(1) amortized."""
        if self._size == self._capacity:
            self.resize(self._capacity * 2)
        self._data[self._size] = value
        self._size += 1

    def resize(self, new_capacity: int) -> None:
        """Time: O(n). Space: O(n) for the new backing array."""
        if new_capacity < self._size:
            raise ValueError("new_capacity must be >= current size")
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    def pop(self) -> Any:
        """Time: O(1). Space: O(1)."""
        if self.is_empty():
            raise IndexError("pop from empty DynamicArray")
        self._size -= 1
        value = self._data[self._size]
        self._data[self._size] = None
        return value

    def copy(self) -> "DynamicArray":
        """Time: O(n). Space: O(n)."""
        new_arr = DynamicArray(self._capacity)
        for i in range(self._size):
            new_arr._data[i] = self._data[i]
        new_arr._size = self._size
        return new_arr

    def __iter__(self) -> Iterator[Any]:
        """Time: O(n). Space: O(1)."""
        for i in range(self._size):
            yield self._data[i]

    def __repr__(self) -> str:
        """Time: O(n). Space: O(n)."""
        return f"DynamicArray(size={self._size}, capacity={self._capacity}, data={self._data[:self._size]})"
