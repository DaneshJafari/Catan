import os
import sys
import unittest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.ds.graph import Graph, GraphEdge


class TestGraph(unittest.TestCase):
    def test_empty_graph_and_vertex_operations(self):
        g = Graph()
        self.assertEqual(g.vertex_count(), 0)
        self.assertEqual(g.edge_count(), 0)

        v0 = g.add_vertex({"pos": (0, 0)})
        v1 = g.add_vertex({"pos": (1, 0)})
        self.assertEqual(v0, 0)
        self.assertEqual(v1, 1)
        self.assertEqual(g.vertex_count(), 2)
        self.assertEqual(g.get_vertex_data(v0), {"pos": (0, 0)})

        g.set_vertex_data(v1, {"pos": (2, 0)})
        self.assertEqual(g.get_vertex_data(v1), {"pos": (2, 0)})

        with self.assertRaises(IndexError):
            g.get_vertex_data(-1)
        with self.assertRaises(IndexError):
            g.get_vertex_data(2)

    def test_unique_shared_edge_reference(self):
        g = Graph()
        v0 = g.add_vertex()
        v1 = g.add_vertex()
        v2 = g.add_vertex()

        e0 = g.add_edge(v0, v1, weight=2)
        e1 = g.add_edge(v1, v2, weight=3, owner="p1")

        self.assertIsInstance(e0, GraphEdge)
        self.assertEqual(g.edge_count(), 2)
        self.assertTrue(g.has_edge(v0, v1))
        self.assertTrue(g.has_edge(v1, v0))
        self.assertFalse(g.has_edge(v0, v2))

        self.assertIs(g.get_edge(e0.edge_id), e0)
        self.assertIs(g.get_edge_between(v0, v1), e0)
        self.assertIs(g.get_edge_between(v1, v0), e0)
        self.assertIs(g.get_incident_edges(v0)[0], e0)
        self.assertIs(g.get_incident_edges(v1)[0], e0)

        e0.owner = "p2"
        self.assertEqual(g.get_edge_between(v1, v0).owner, "p2")
        self.assertEqual(g.get_edge(e0.edge_id).owner, "p2")

        self.assertEqual(e1.other(v1), v2)
        self.assertEqual(e1.other(v2), v1)
        with self.assertRaises(ValueError):
            e1.other(v0)

    def test_neighbors_and_degree(self):
        g = Graph()
        for _ in range(4):
            g.add_vertex()
        g.add_edge(0, 1, weight=1)
        g.add_edge(0, 2, weight=2)
        g.add_edge(0, 3, weight=3)

        self.assertEqual(g.degree(0), 3)
        self.assertEqual(g.degree(1), 1)
        self.assertEqual(g.get_neighbors(0), [1, 2, 3])
        self.assertEqual(g.get_neighbors(2), [0])

    def test_invalid_edges(self):
        g = Graph()
        g.add_vertex()
        g.add_vertex()

        with self.assertRaises(ValueError):
            g.add_edge(0, 0, weight=1)
        with self.assertRaises(ValueError):
            g.add_edge(0, 1, weight=0)
        with self.assertRaises(ValueError):
            g.add_edge(0, 1, weight=-2)
        with self.assertRaises(IndexError):
            g.add_edge(0, 5, weight=1)

        g.add_edge(0, 1, weight=2)
        with self.assertRaises(ValueError):
            g.add_edge(0, 1, weight=2)
        with self.assertRaises(ValueError):
            g.add_edge(1, 0, weight=3)

        with self.assertRaises(IndexError):
            g.get_edge(-1)
        with self.assertRaises(IndexError):
            g.get_edge(1)

    def test_catan_scale_54_vertices_72_edges(self):
        g = Graph()
        for i in range(54):
            g.add_vertex(i)
        for i in range(54):
            g.add_edge(i, (i + 1) % 54, weight=(i % 3) + 1)
        for i in range(18):
            g.add_edge(i, i + 27, weight=(i % 3) + 1)

        self.assertEqual(g.vertex_count(), 54)
        self.assertEqual(g.edge_count(), 72)


if __name__ == "__main__":
    unittest.main()
