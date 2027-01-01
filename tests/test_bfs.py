from backend.algorithms.bfs import bfs
from backend.algorithms.dijkstra import dijkstra
from backend.ds.graph import Graph


def test_prefers_fewer_edges_over_lower_weight():
    g = Graph()
    for _ in range(3):
        g.add_vertex()
    e_direct = g.add_edge(0, 2, weight=3)
    g.add_edge(0, 1, weight=1)
    g.add_edge(1, 2, weight=1)

    res_bfs = bfs(g, sources=[0], target=2)
    res_dij = dijkstra(g, sources=[0], target=2)

    assert res_bfs["reachable"] is True
    assert res_bfs["road_count"] == 1
    assert res_bfs["total_weight"] == 3
    assert res_bfs["vertices"] == [0, 2]
    assert res_bfs["edges"] == [e_direct.edge_id]

    assert res_dij["road_count"] == 2
    assert res_dij["total_weight"] == 2


def test_multi_source_and_target_in_sources():
    g = Graph()
    for _ in range(5):
        g.add_vertex()
    g.add_edge(0, 1, weight=1)
    g.add_edge(1, 2, weight=1)
    e32 = g.add_edge(3, 2, weight=3)

    res = bfs(g, sources=[0, 3], target=2)
    assert res["reachable"] is True
    assert res["road_count"] == 1
    assert res["total_weight"] == 3
    assert res["vertices"] == [3, 2]
    assert res["edges"] == [e32.edge_id]

    res_same = bfs(g, sources=[0, 2], target=2)
    assert res_same["reachable"] is True
    assert res_same["road_count"] == 0
    assert res_same["total_weight"] == 0
    assert res_same["vertices"] == [2]
    assert res_same["edges"] == []


def test_duplicate_and_adjacent_sources():
    g = Graph()
    for _ in range(3):
        g.add_vertex()
    g.add_edge(0, 1, weight=1)
    e12 = g.add_edge(1, 2, weight=1)

    res = bfs(g, sources=[0, 0, 1, 1], target=2)
    assert res["reachable"] is True
    assert res["vertices"] == [1, 2]
    assert res["edges"] == [e12.edge_id]
    assert res["road_count"] == 1
    assert res["total_weight"] == 1


def test_skips_owned_edges_and_blocked_vertices():
    g = Graph()
    for _ in range(6):
        g.add_vertex()
    g.add_edge(0, 1, weight=1, owner="p2")
    g.add_edge(1, 3, weight=1)
    g.add_edge(0, 2, weight=1)
    g.add_edge(2, 3, weight=1)
    e04 = g.add_edge(0, 4, weight=2)
    e45 = g.add_edge(4, 5, weight=1)
    e53 = g.add_edge(5, 3, weight=3)

    res = bfs(g, sources=[0], target=3, blocked_vertices={2})
    assert res["reachable"] is True
    assert res["road_count"] == 3
    assert res["total_weight"] == 6
    assert res["vertices"] == [0, 4, 5, 3]
    assert res["edges"] == [e04.edge_id, e45.edge_id, e53.edge_id]

    res_blocked_target = bfs(g, sources=[0], target=3, blocked_vertices={3})
    assert res_blocked_target["reachable"] is False
    assert res_blocked_target["total_weight"] is None


def test_unreachable_and_invalid_target():
    g = Graph()
    for _ in range(4):
        g.add_vertex()
    g.add_edge(0, 1, weight=1)
    g.add_edge(2, 3, weight=1)

    res = bfs(g, sources=[0], target=3)
    assert res["reachable"] is False
    assert res["edges"] == []
    assert res["road_count"] == 0
    assert res["total_weight"] is None

    res_invalid = bfs(g, sources=[0], target=-1)
    assert res_invalid["reachable"] is False
