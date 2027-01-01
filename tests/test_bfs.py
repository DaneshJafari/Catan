import pytest
from backend.algorithms.bfs import bfs


class SimpleGraph:
    def __init__(self, adj):
        self.adj = adj

    def neighbors(self, v):
        return self.adj.get(v, [])


def test_target_already_in_sources():
    g = SimpleGraph({0: [], 5: []})
    r = bfs(g, [0, 5], 0)
    assert r.reachable is True
    assert r.new_roads == 0
    assert r.total_weight == 0
    assert list(r.vertices) == [0]
    assert list(r.edges) == []


def test_bfs_vs_weight():
    # S->A->T weights 3+3; S->B->C->T weights 1+1+1
    g = SimpleGraph({
        "S": [("A", "e1", 3), ("B", "e2", 1)],
        "A": [("T", "e3", 3)],
        "B": [("C", "e4", 1)],
        "C": [("T", "e5", 1)],
        "T": [],
    })
    r = bfs(g, ["S"], "T")
    assert r.reachable is True
    assert r.new_roads == 2
    assert r.total_weight == 6


def test_multi_source_closest():
    g = SimpleGraph({
        "S1": [("X", "e1", 1)],
        "S2": [("X", "e2", 1)],
        "X": [("T", "e3", 1)],
        "T": [],
    })
    r = bfs(g, ["S1", "S2"], "T")
    assert r.reachable is True
    assert r.new_roads == 2


def test_opponent_blocking():
    g = SimpleGraph({
        "S": [("A", "e1", 1), ("B", "e2", 1)],
        "A": [("T", "e3", 1)],
        "B": [("C", "e4", 1)],
        "C": [("T", "e5", 1)],
        "T": [],
    })
    # block vertex A, forces reroute via B->C
    r = bfs(g, ["S"], "T", vertex_blocked=lambda v: v == "A")
    assert r.reachable is True
    assert list(r.vertices) == ["S", "B", "C", "T"]
    assert list(r.edges) == ["e2", "e4", "e5"]
    assert r.new_roads == 3
    assert r.total_weight == 3

    # block all intermediate -> unreachable
    r2 = bfs(g, ["S"], "T", vertex_blocked=lambda v: v in ("A", "B", "C"))
    assert r2.reachable is False


def test_unreachable_and_immutable():
    g = SimpleGraph({"S": [], "T": []})
    r = bfs(g, ["S"], "T")
    assert r.reachable is False
    # graph untouched
    assert g.adj == {"S": [], "T": []}


def test_edge_free_filter():
    g = SimpleGraph({"S": [("T", "e1", 2)]})
    r = bfs(g, ["S"], "T", edge_free=lambda e: False)
    assert r.reachable is False
    r2 = bfs(g, ["S"], "T")
    assert r2.reachable is True
    assert r2.total_weight == 2


def test_exact_vertex_and_edge_order():
    g = SimpleGraph({
        "S": [("A", "e1", 1)],
        "A": [("B", "e2", 2)],
        "B": [("T", "e3", 3)],
        "T": [],
    })
    r = bfs(g, ["S"], "T")
    assert r.reachable is True
    assert list(r.vertices) == ["S", "A", "B", "T"]
    assert list(r.edges) == ["e1", "e2", "e3"]
    assert r.new_roads == 3
    assert r.total_weight == 6
    assert r.required_wood == 6
    assert r.required_brick == 6


def test_duplicate_sources():
    # duplicate sources must not be enqueued twice or break the path
    g = SimpleGraph({
        0: [("T", "e1", 1)],
        "T": [],
    })
    r = bfs(g, [0, 0], "T")
    assert r.reachable is True
    assert list(r.vertices) == [0, "T"]
    assert list(r.edges) == ["e1"]
    assert r.new_roads == 1
    assert r.total_weight == 1


def test_two_adjacent_sources_starts_at_closer():
    # A and B are adjacent; B is 1 hop from T while A is 2 hops via B,
    # so the route must start at the closer source B (1 road, weight 1)
    g = SimpleGraph({
        "A": [("B", "e1", 1)],
        "B": [("A", "e1", 1), ("T", "e2", 1)],
        "T": [],
    })
    r = bfs(g, ["A", "B"], "T")
    assert r.reachable is True
    assert list(r.vertices) == ["B", "T"]
    assert list(r.edges) == ["e2"]
    assert r.new_roads == 1
    assert r.total_weight == 1
