from backend.algorithms.longest_road import find_longest_road
from backend.ds.graph import Graph


def test_no_roads():
    g = Graph()
    for _ in range(4):
        g.add_vertex()
    g.add_edge(0, 1, weight=2, owner="p2")

    length, path = find_longest_road(g, "p1")
    assert length == 0
    assert path == []


def test_simple_chain_ignores_weights():
    g = Graph()
    for _ in range(6):
        g.add_vertex()
    g.add_edge(0, 1, weight=3, owner="p1")
    g.add_edge(1, 2, weight=2, owner="p1")
    g.add_edge(2, 3, weight=1, owner="p1")
    g.add_edge(3, 4, weight=3, owner="p1")
    g.add_edge(4, 5, weight=2, owner="p1")

    length, path = find_longest_road(g, "p1")
    assert length == 5
    assert len(set(path)) == 5


def test_branching_and_disconnected_components():
    g = Graph()
    for _ in range(9):
        g.add_vertex()
    g.add_edge(0, 1, owner="p1")
    g.add_edge(1, 2, owner="p1")
    g.add_edge(2, 3, owner="p1")
    g.add_edge(3, 4, owner="p1")
    g.add_edge(2, 5, owner="p1")
    g.add_edge(6, 7, owner="p1")
    g.add_edge(7, 8, owner="p1")

    length, path = find_longest_road(g, "p1")
    assert length == 4
    assert len(set(path)) == 4


def test_cycle_and_figure_six():
    g = Graph()
    for _ in range(8):
        g.add_vertex()
    for i in range(6):
        g.add_edge(i, (i + 1) % 6, owner="p1")

    length, path = find_longest_road(g, "p1")
    assert length == 6
    assert len(set(path)) == 6

    g.add_edge(0, 6, owner="p1")
    g.add_edge(6, 7, owner="p1")

    length, path = find_longest_road(g, "p1")
    assert length == 8
    assert len(set(path)) == 8


def test_blocked_by_opponent_settlement():
    g = Graph()
    for _ in range(7):
        g.add_vertex()
    for i in range(6):
        g.add_edge(i, i + 1, owner="p1")

    length, path = find_longest_road(g, "p1", blocked_vertices={3})
    assert length == 3
    assert len(set(path)) == 3

    length_end, _ = find_longest_road(g, "p1", blocked_vertices={0, 6})
    assert length_end == 6


def test_blocked_at_figure_six_junction():
    g = Graph()
    for _ in range(8):
        g.add_vertex()
    for i in range(6):
        g.add_edge(i, (i + 1) % 6, owner="p1")
    g.add_edge(0, 6, owner="p1")
    g.add_edge(6, 7, owner="p1")

    length, path = find_longest_road(g, "p1", blocked_vertices={0})
    assert length == 6
    assert len(set(path)) == 6
