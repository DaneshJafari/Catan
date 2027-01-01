"""Multi-source BFS route advisor for the Catan project."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, List, Optional

from backend.ds.dynamic_array import DynamicArray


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
    def __init__(self, capacity: int = 1024) -> None:
        self._data: List[Any] = [None] * capacity
        self._cap = capacity
        self._head = 0
        self._tail = 0
        self._size = 0

    def is_empty(self) -> bool:
        return self._size == 0

    def enqueue(self, item: Any) -> None:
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
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        item = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._cap
        self._size -= 1
        return item


def _neighbors(graph: Any, v: Any) -> List[Any]:
    for name in ("neighbors", "adjacency", "get_neighbors", "adjacent"):
        fn = getattr(graph, name, None)
        if callable(fn):
            return list(fn(v))
    if hasattr(graph, "adj") and hasattr(graph.adj, "get"):
        return list(graph.adj.get(v, []))
    raise TypeError("graph must expose a neighbors/adjacency method")


def _make_queue(queue: Any) -> Any:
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
    """Multi-source BFS minimizing number of new roads (hop count)."""
    src_list = list(sources)
    edge_free = edge_free or (lambda _e: True)
    vertex_blocked = vertex_blocked or (lambda _v: False)

    if target in src_list:
        verts = DynamicArray()
        verts.append(target)
        edges = DynamicArray()
        return BfsResult(True, verts, edges, 0, 0, 0, 0)

    q = _make_queue(queue)
    visited: set = set(src_list)
    dist: dict = {s: 0 for s in src_list}
    parent: dict = {}
    parent_edge: dict = {}
    parent_weight: dict = {}

    for s in src_list:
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
            if nbr in visited:
                continue
            if nbr != target and vertex_blocked(nbr):
                continue
            visited.add(nbr)
            dist[nbr] = dist[v] + 1
            parent[nbr] = v
            parent_edge[nbr] = eid
            parent_weight[nbr] = w
            q.enqueue(nbr)

    if target not in visited:
        return BfsResult(False, DynamicArray(), DynamicArray(), 0, 0, 0, 0)

    path_verts: List[Any] = []
    path_edges: List[Any] = []
    cur = target
    while cur not in src_list:
        path_verts.append(cur)
        path_edges.append(parent_edge[cur])
        cur = parent[cur]
    path_verts.append(cur)
    path_verts.reverse()
    path_edges.reverse()

    total_weight = sum(parent_weight[v] for v in path_verts[1:])

    verts = DynamicArray()
    for x in path_verts:
        verts.append(x)
    edges = DynamicArray()
    for e in path_edges:
        edges.append(e)

    return BfsResult(True, verts, edges, len(path_edges), total_weight, total_weight, total_weight)
