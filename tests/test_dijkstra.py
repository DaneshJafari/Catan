import os
import sys
import unittest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.algorithms.dijkstra import dijkstra
from backend.ds.graph import Graph


class TestDijkstra(unittest.TestCase):
    def test_prefers_lower_weight_over_fewer_edges(self):
        g = Graph()
        for _ in range(3):
            g.add_vertex()
        e_direct = g.add_edge(0, 2, weight=3)
        e01 = g.add_edge(0, 1, weight=1)
        e12 = g.add_edge(1, 2, weight=1)

        res = dijkstra(g, sources=[0], target=2)
        self.assertTrue(res["reachable"])
        self.assertEqual(res["total_weight"], 2)
        self.assertEqual(res["road_count"], 2)
        self.assertEqual(res["vertices"], [0, 1, 2])
        self.assertEqual(res["edges"], [e01.edge_id, e12.edge_id])
        self.assertNotIn(e_direct.edge_id, res["edges"])

    def test_multi_source_and_target_in_sources(self):
        g = Graph()
        for _ in range(5):
            g.add_vertex()
        g.add_edge(0, 1, weight=3)
        g.add_edge(1, 2, weight=3)
        e34 = g.add_edge(3, 4, weight=1)
        e42 = g.add_edge(4, 2, weight=1)

        res = dijkstra(g, sources=[0, 3], target=2)
        self.assertTrue(res["reachable"])
        self.assertEqual(res["total_weight"], 2)
        self.assertEqual(res["vertices"], [3, 4, 2])
        self.assertEqual(res["edges"], [e34.edge_id, e42.edge_id])

        # Target already a source
        res_same = dijkstra(g, sources=[0, 2], target=2)
        self.assertTrue(res_same["reachable"])
        self.assertEqual(res_same["total_weight"], 0)
        self.assertEqual(res_same["road_count"], 0)
        self.assertEqual(res_same["vertices"], [2])
        self.assertEqual(res_same["edges"], [])

    def test_skips_owned_edges_and_blocked_vertices(self):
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
        self.assertTrue(res["reachable"])
        self.assertEqual(res["total_weight"], 4)
        self.assertEqual(res["vertices"], [0, 4, 3])
        self.assertEqual(res["edges"], [e04.edge_id, e43.edge_id])

        # If target itself is blocked -> unreachable
        res_blocked_target = dijkstra(g, sources=[0], target=3, blocked_vertices={3})
        self.assertFalse(res_blocked_target["reachable"])
        self.assertIsNone(res_blocked_target["total_weight"])

    def test_unreachable_and_invalid_target(self):
        g = Graph()
        for _ in range(4):
            g.add_vertex()
        g.add_edge(0, 1, weight=1)
        g.add_edge(2, 3, weight=1)

        res = dijkstra(g, sources=[0], target=3)
        self.assertFalse(res["reachable"])
        self.assertEqual(res["edges"], [])
        self.assertEqual(res["road_count"], 0)
        self.assertIsNone(res["total_weight"])

        res_invalid = dijkstra(g, sources=[0], target=99)
        self.assertFalse(res_invalid["reachable"])

    def test_lazy_deletion_multiple_relaxations(self):
        g = Graph()
        for _ in range(4):
            g.add_vertex()
        g.add_edge(0, 3, weight=10)
        g.add_edge(0, 1, weight=3)
        e02 = g.add_edge(0, 2, weight=1)
        e21 = g.add_edge(2, 1, weight=1)
        e13 = g.add_edge(1, 3, weight=6)

        res = dijkstra(g, sources=[0], target=3)
        self.assertTrue(res["reachable"])
        self.assertEqual(res["total_weight"], 8)
        self.assertEqual(res["vertices"], [0, 2, 1, 3])
        self.assertEqual(res["edges"], [e02.edge_id, e21.edge_id, e13.edge_id])


if __name__ == "__main__":
    unittest.main()
