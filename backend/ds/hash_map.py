"""HashMap with separate chaining (SinglyLinkedList buckets) for the Catan project."""

from __future__ import annotations
from typing import Any, Callable, Iterator, List, Optional, Tuple
from .linked_list import SinglyLinkedList


class HashMap:
    """A hash map with separate chaining and controlled load-factor expansion.

    Args:
        capacity: initial bucket-array size.
        load_factor: size/capacity threshold above which the table doubles.
        hash_func: optional custom hash; defaults to the built-in ``hash``.
    """

    def __init__(self, capacity: int = 8, load_factor: float = 0.75, hash_func: Optional[Callable[[Any], int]] = None) -> None:
        """Time: O(capacity). Space: O(capacity)."""
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        if not (0 < load_factor <= 1):
            raise ValueError("load_factor must be in (0, 1]")
        self._capacity: int = capacity
        self._load_factor: float = load_factor
        self._hash_func: Callable[[Any], int] = hash_func or hash
        self._buckets: List[Optional[SinglyLinkedList]] = [None] * capacity
        self._size: int = 0

    def _bucket_index(self, key: Any) -> int:
        """Time: O(1) average. Space: O(1)."""
        return self._hash_func(key) % self._capacity

    def put(self, key: Any, value: Any) -> None:
        """Insert or update ``key``.

        Time: average O(1) when load factor is below threshold; worst case
        O(k) for a single chain of length k plus O(capacity) rehash when
        expansion is triggered. Space: O(k) for the chain, O(new capacity)
        on rehash.
        """
        idx = self._bucket_index(key)
        if self._buckets[idx] is None:
            self._buckets[idx] = SinglyLinkedList()
        updated = self._buckets[idx].insert(key, value)
        if not updated:
            return
        self._size += 1
        if self._size > self._capacity * self._load_factor:
            self.rehash(self._capacity * 2)

    def get(self, key: Any, default: Any = None) -> Any:
        """Return the value for ``key`` or ``default``.

        Time: average O(1) (single chain lookup); worst case O(k) where k is
        the chain length. Space: O(1).
        """
        idx = self._bucket_index(key)
        bucket = self._buckets[idx]
        if bucket is None or not bucket.contains(key):
            return default
        return bucket.find(key)

    def contains(self, key: Any) -> bool:
        """Time: average O(1), worst case O(k). Space: O(1)."""
        idx = self._bucket_index(key)
        bucket = self._buckets[idx]
        return bucket is not None and bucket.contains(key)

    def __contains__(self, key: Any) -> bool:
        """Time: same as ``contains`` (average O(1), worst case O(k)). Space: O(1)."""
        return self.contains(key)

    def remove(self, key: Any) -> Any:
        """Remove and return the value; raises KeyError if absent.

        Time: average O(1), worst case O(k) for chain traversal plus O(1)
        unlink. Space: O(1).
        """
        idx = self._bucket_index(key)
        bucket = self._buckets[idx]
        if bucket is None or not bucket.contains(key):
            raise KeyError(key)
        value = bucket.find(key)
        bucket.delete(key)
        self._size -= 1
        return value

    def rehash(self, new_capacity: Optional[int] = None) -> None:
        """Expand/contract the bucket array, reinserting every pair.

        Time: O(n + new_capacity). Space: O(new_capacity) for the new array.
        """
        if new_capacity is None:
            new_capacity = self._capacity * 2
        if new_capacity < self._size:
            raise ValueError("new_capacity must be >= current size")
        new_buckets: List[Optional[SinglyLinkedList]] = [None] * new_capacity
        for bucket in self._buckets:
            if bucket is None:
                continue
            for key, value in bucket:
                idx = self._hash_func(key) % new_capacity
                if new_buckets[idx] is None:
                    new_buckets[idx] = SinglyLinkedList()
                new_buckets[idx].insert(key, value)
        self._buckets = new_buckets
        self._capacity = new_capacity

    def size(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._size

    def __len__(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._size

    def keys(self) -> List[Any]:
        """Time: O(capacity + n). Space: O(n)."""
        out: List[Any] = []
        for bucket in self._buckets:
            if bucket is not None:
                for k, _ in bucket:
                    out.append(k)
        return out

    def values(self) -> List[Any]:
        """Time: O(capacity + n). Space: O(n)."""
        out: List[Any] = []
        for bucket in self._buckets:
            if bucket is not None:
                for _, v in bucket:
                    out.append(v)
        return out

    def items(self) -> Iterator[Tuple[Any, Any]]:
        """Time: O(capacity + n) to traverse, O(1) per item. Space: O(1)."""
        for bucket in self._buckets:
            if bucket is not None:
                yield from bucket

    def load_factor(self) -> float:
        """Time: O(1). Space: O(1)."""
        return self._size / self._capacity

    def capacity(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._capacity

    def __repr__(self) -> str:
        """Time: O(1). Space: O(1)."""
        return f"HashMap(size={self._size}, capacity={self._capacity})"
