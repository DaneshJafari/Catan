"""Singly linked list for hash-map separate chaining."""

from __future__ import annotations
from typing import Any, Iterator, Optional


class Node:
    def __init__(self, key: Any, value: Any) -> None:
        """Time: O(1). Space: O(1)."""
        self.key = key
        self.value = value
        self.next: Optional["Node"] = None


class SinglyLinkedList:
    def __init__(self) -> None:
        """Time: O(1). Space: O(1)."""
        self._head: Optional[Node] = None
        self._size: int = 0

    def insert(self, key: Any, value: Any) -> bool:
        """Time: O(k) to traverse the chain (k = chain length), O(1) for a new head.
        Space: O(1). Returns True if new, False if updated."""
        cur = self._head
        while cur is not None:
            if cur.key == key:
                cur.value = value
                return False
            cur = cur.next
        node = Node(key, value)
        node.next = self._head
        self._head = node
        self._size += 1
        return True

    def find(self, key: Any) -> Optional[Any]:
        """Time: O(k) (chain traversal). Space: O(1)."""
        cur = self._head
        while cur is not None:
            if cur.key == key:
                return cur.value
            cur = cur.next
        return None

    def get(self, key: Any) -> Optional[Any]:
        """Time: O(k) (delegates to find). Space: O(1)."""
        return self.find(key)

    def delete(self, key: Any) -> bool:
        """Time: O(k) (chain traversal). Space: O(1)."""
        cur = self._head
        prev = None
        while cur is not None:
            if cur.key == key:
                if prev is None:
                    self._head = cur.next
                else:
                    prev.next = cur.next
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def contains(self, key: Any) -> bool:
        """Time: O(k) (chain traversal). Space: O(1)."""
        cur = self._head
        while cur is not None:
            if cur.key == key:
                return True
            cur = cur.next
        return False

    def _iter_nodes(self) -> Iterator[Node]:
        """Time: O(k). Space: O(1)."""
        cur = self._head
        while cur is not None:
            yield cur
            cur = cur.next

    def is_empty(self) -> bool:
        """Time: O(1). Space: O(1)."""
        return self._head is None

    def size(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._size

    def __len__(self) -> int:
        """Time: O(1). Space: O(1)."""
        return self._size

    def __iter__(self) -> Iterator[tuple]:
        """Time: O(n). Space: O(1)."""
        cur = self._head
        while cur is not None:
            yield (cur.key, cur.value)
            cur = cur.next
