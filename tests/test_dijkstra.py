from backend.algorithms.dijkstra import dijkstra
from backend.ds.graph import Graph


def test_prefers_lower_weight_over_fewer_edges():
    g = Graph()
    for _ in range(3):
        g.add_vertex()
    e_direct = g.add_edge(0, 2, weight=3)
    e01 = g.add_edge(0, 1, weight=1)
    e12 = g.add_edge(1, 2, weight=1)

    res = dijkstra(g, sources=[0], target=2)
    assert res["reachable"] is True
    assert res["total_weight"] == 2
    assert res["road_count"] == 2
    assert res["vertices"] == [0, 1, 2]
    assert res["edges"] == [e01.edge_id, e12.edge_id]
    assert e_direct.edge_id not in res["edges"]


def test_multi_source_and_target_in_sources():
    g = Graph()
    for _ in range(5):
        g.add_vertex()
    g.add_edge(0, 1, weight=3)
    g.add_edge(1, 2, weight=3)
    e34 = g.add_edge(3, 4, weight=1)
    e42 = g.add_edge(4, 2, weight=1)

    res = dijkstra(g, sources=[0, 3], target=2)
    assert res["reachable"] is True
    assert res["total_weight"] == 2
    assert res["vertices"] == [3, 4, 2]
    assert res["edges"] == [e34.edge_id, e42.edge_id]

    res_same = dijkstra(g, sources=[0, 2], target=2)
    assert res_same["reachable"] is True
    assert res_same["total_weight"] == 0
    assert res_same["road_count"] == 0
    assert res_same["vertices"] == [2]
    assert res_same["edges"] == []


def test_skips_owned_edges_and_blocked_vertices():
    g = Graph()
    for _ in range(5):
        g.add_vertex()
    g.add_edge(0, 1, weight=1, owner="p2")
    g.add_edge(1, 3, weight=1)
    g.add_edge(0, 2, weight=1)
    g.add_edge(2, 3, weight=2)
    e04 = g.add_edge(0, 4, weight=2)
    e43 = g.add_edge(4, 3, weight=2)

    res = dijkstra(g, sources=[0], target=3, blocked_vertices={2})
    assert res["reachable"] is True
    assert res["total_weight"] == 4
    assert res["vertices"] == [0, 4, 3]
    assert res["edges"] == [e04.edge_id, e43.edge_id]

    res_blocked_target = dijkstra(g, sources=[0], target=3, blocked_vertices={3})
    assert res_blocked_target["reachable"] is False
    assert res_blocked_target["total_weight"] is None


def test_unreachable_and_invalid_target():
    g = Graph()
    for _ in range(4):
        g.add_vertex()
    g.add_edge(0, 1, weight=1)
    g.add_edge(2, 3, weight=1)

    res = dijkstra(g, sources=[0], target=3)
    assert res["reachable"] is False
    assert res["edges"] == []
    assert res["road_count"] == 0
    assert res["total_weight"] is None

    res_invalid = dijkstra(g, sources=[0], target=99)
    assert res_invalid["reachable"] is False


def test_lazy_deletion_multiple_relaxations():
    g = Graph()
    for _ in range(4):
        g.add_vertex()
    g.add_edge(0, 3, weight=10)
    g.add_edge(0, 1, weight=3)
    e02 = g.add_edge(0, 2, weight=1)
    e21 = g.add_edge(2, 1, weight=1)
    e13 = g.add_edge(1, 3, weight=6)

    res = dijkstra(g, sources=[0], target=3)
    assert res["reachable"] is True
    assert res["total_weight"] == 8
    assert res["vertices"] == [0, 2, 1, 3]
    assert res["edges"] == [e02.edge_id, e21.edge_id, e13.edge_id]
