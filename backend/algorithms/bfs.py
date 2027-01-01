"""Multi-source BFS route advisor for the Catan project.

Time: O(V + E) where V is vertices and E edges.
Space: O(V) for the queue and visited/parent map.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, List, Optional

from backend.ds.dynamic_array import DynamicArray
from backend.ds.hash_map import HashMap


@dataclass
class BfsResult:
    reachable: bool
    vertices: DynamicArray
    edges: DynamicArray
    new_roads: int
    total_weight: int
    required_wood: int
    required_brick: int


class _FallbackQueue:
    """Internal circular queue fallback when CircularQueue is unavailable.

    Time: O(1) per enqueue/dequeue (amortized O(1) on resize).
    Space: O(capacity).
    """

    def __init__(self, capacity: int = 1024) -> None:
        """Time: O(capacity). Space: O(capacity)."""
        self._data: List[Any] = [None] * capacity
        self._cap = capacity
        self._head = 0
        self._tail = 0
        self._size = 0

    def is_empty(self) -> bool:
        """Time: O(1). Space: O(1)."""
        return self._size == 0

    def enqueue(self, item: Any) -> None:
        """Time: amortized O(1). Space: O(1) amortized."""
        if self._size == self._cap:
            self._cap *= 2
            new = [None] * self._cap
            for i in range(self._size):
                new[i] = self._data[(self._head + i) % (self._cap // 2)]
            self._data = new
            self._head = 0
            self._tail = self._size
        self._data[self._tail] = item
        self._tail = (self._tail + 1) % self._cap
        self._size += 1

    def dequeue(self) -> Any:
        """Time: O(1). Space: O(1)."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        item = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._cap
        self._size -= 1
        return item


def _neighbors(graph: Any, v: Any) -> List[Any]:
    """Return adjacency list of v. Time: O(deg(v)). Space: O(deg(v))."""
    for name in ("neighbors", "adjacency", "get_neighbors", "adjacent"):
        fn = getattr(graph, name, None)
        if callable(fn):
            return list(fn(v))
    if hasattr(graph, "adj") and hasattr(graph.adj, "get"):
        return list(graph.adj.get(v, []))
    raise TypeError("graph must expose a neighbors/adjacency method")


def _make_queue(queue: Any) -> Any:
    """Resolve the queue argument. Time: O(1). Space: O(1)."""
    if queue is None:
        try:
            from backend.ds.circular_queue import CircularQueue

            return CircularQueue(max_size=1024)
        except Exception:
            return _FallbackQueue()
    if callable(queue) and not hasattr(queue, "enqueue"):
        return queue()
    return queue


def bfs(graph: Any, sources: Any, target: Any, *,
        edge_free: Optional[Callable[[Any], bool]] = None,
        vertex_blocked: Optional[Callable[[Any], bool]] = None,
        queue: Any = None) -> BfsResult:
    """Multi-source BFS minimizing number of new roads (hop count).

    Time: O(V + E). Space: O(V).
    """
    src_list = list(sources)
    edge_free = edge_free or (lambda _e: True)
    vertex_blocked = vertex_blocked or (lambda _v: False)

    # sources map: vertex -> None (marks visited + source membership)
    sources_map = HashMap()
    for s in src_list:
        if not sources_map.contains(s):
            sources_map.put(s, None)

    if sources_map.contains(target):
        verts = DynamicArray()
        verts.append(target)
        edges = DynamicArray()
        return BfsResult(True, verts, edges, 0, 0, 0, 0)

    q = _make_queue(queue)
    # parent map: vertex -> (prev_vertex, edge_id, weight); sources -> None
    parent_map = HashMap()
    for s in src_list:
        if not parent_map.contains(s):
            parent_map.put(s, None)
            q.enqueue(s)

    while not q.is_empty():
        v = q.dequeue()
        if v == target:
            break
        for item in _neighbors(graph, v):
            if len(item) == 2:
                nbr, eid = item
                w = 1
            else:
                nbr, eid, w = item[0], item[1], item[2]
            if not edge_free(eid):
                continue
            if parent_map.contains(nbr):
                continue
            if nbr != target and vertex_blocked(nbr):
                continue
            parent_map.put(nbr, (v, eid, w))
            q.enqueue(nbr)
            if nbr == target:
                break

    if not parent_map.contains(target):
        return BfsResult(False, DynamicArray(), DynamicArray(), 0, 0, 0, 0)

    # rebuild path using DynamicArray only; walk backwards, then pop into result
    backward_verts = DynamicArray()
    backward_edges = DynamicArray()
    total_weight = 0
    cur = target
    while not sources_map.contains(cur):
        entry = parent_map.get(cur)
        prev, eid, w = entry
        backward_verts.append(cur)
        backward_edges.append(eid)
        total_weight += w
        cur = prev
    backward_verts.append(cur)

    verts = DynamicArray()
    edges = DynamicArray()
    # pop backwards into result (reverses order)
    while not backward_verts.is_empty():
        verts.append(backward_verts.pop())
    while not backward_edges.is_empty():
        edges.append(backward_edges.pop())

    return BfsResult(True, verts, edges, len(edges), total_weight, total_weight, total_weight)
