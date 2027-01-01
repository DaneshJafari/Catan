import pytest
from backend.ds.graph import Graph, GraphEdge


def test_empty_graph_and_vertex_operations():
    g = Graph()
    assert g.vertex_count() == 0
    assert g.edge_count() == 0

    v0 = g.add_vertex({"pos": (0, 0)})
    v1 = g.add_vertex({"pos": (1, 0)})
    assert v0 == 0
    assert v1 == 1
    assert g.vertex_count() == 2
    assert g.get_vertex_data(v0) == {"pos": (0, 0)}

    g.set_vertex_data(v1, {"pos": (2, 0)})
    assert g.get_vertex_data(v1) == {"pos": (2, 0)}

    with pytest.raises(IndexError):
        g.get_vertex_data(-1)
    with pytest.raises(IndexError):
        g.get_vertex_data(2)


def test_unique_shared_edge_reference():
    g = Graph()
    v0 = g.add_vertex()
    v1 = g.add_vertex()
    v2 = g.add_vertex()

    e0 = g.add_edge(v0, v1, weight=2)
    e1 = g.add_edge(v1, v2, weight=3, owner="p1")

    assert isinstance(e0, GraphEdge)
    assert g.edge_count() == 2
    assert g.has_edge(v0, v1)
    assert g.has_edge(v1, v0)
    assert not g.has_edge(v0, v2)

    assert g.get_edge(e0.edge_id) is e0
    assert g.get_edge_between(v0, v1) is e0
    assert g.get_edge_between(v1, v0) is e0
    assert g.get_incident_edges(v0)[0] is e0
    assert g.get_incident_edges(v1)[0] is e0

    e0.owner = "p2"
    assert g.get_edge_between(v1, v0).owner == "p2"
    assert g.get_edge(e0.edge_id).owner == "p2"

    assert e1.other(v1) == v2
    assert e1.other(v2) == v1
    with pytest.raises(ValueError):
        e1.other(v0)


def test_neighbors_and_degree():
    g = Graph()
    for _ in range(4):
        g.add_vertex()
    g.add_edge(0, 1, weight=1)
    g.add_edge(0, 2, weight=2)
    g.add_edge(0, 3, weight=3)

    assert g.degree(0) == 3
    assert g.degree(1) == 1
    assert g.get_neighbors(0) == [1, 2, 3]
    assert g.get_neighbors(2) == [0]


def test_invalid_edges():
    g = Graph()
    g.add_vertex()
    g.add_vertex()

    with pytest.raises(ValueError):
        g.add_edge(0, 0, weight=1)
    with pytest.raises(ValueError):
        g.add_edge(0, 1, weight=0)
    with pytest.raises(ValueError):
        g.add_edge(0, 1, weight=-2)
    with pytest.raises(IndexError):
        g.add_edge(0, 5, weight=1)

    g.add_edge(0, 1, weight=2)
    with pytest.raises(ValueError):
        g.add_edge(0, 1, weight=2)
    with pytest.raises(ValueError):
        g.add_edge(1, 0, weight=3)

    with pytest.raises(IndexError):
        g.get_edge(-1)
    with pytest.raises(IndexError):
        g.get_edge(1)


def test_catan_scale_54_vertices_72_edges():
    g = Graph()
    for i in range(54):
        g.add_vertex(i)
    for i in range(54):
        g.add_edge(i, (i + 1) % 54, weight=(i % 3) + 1)
    for i in range(18):
        g.add_edge(i, i + 27, weight=(i % 3) + 1)

    assert g.vertex_count() == 54
    assert g.edge_count() == 72
