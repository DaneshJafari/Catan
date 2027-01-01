"""Data structures package. Rozan's structures are exported eagerly;
teammate structures are imported defensively to avoid circular issues."""

from __future__ import annotations

from .dynamic_array import DynamicArray
from .stack import Stack
from .linked_list import SinglyLinkedList, Node
from .hash_map import HashMap

try:
    from .circular_queue import CircularQueue
except Exception:
    CircularQueue = None  # type: ignore

try:
    from .min_heap import MinHeap
except Exception:
    MinHeap = None  # type: ignore

try:
    from .avl_tree import AVLTree
except Exception:
    AVLTree = None  # type: ignore

try:
    from .graph import Graph
except Exception:
    Graph = None  # type: ignore

__all__ = [
    "DynamicArray",
    "Stack",
    "SinglyLinkedList",
    "Node",
    "HashMap",
    "CircularQueue",
    "MinHeap",
    "AVLTree",
    "Graph",
]
