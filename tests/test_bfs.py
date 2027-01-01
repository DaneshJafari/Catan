import os
import sys
import unittest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.algorithms.bfs import bfs
from backend.algorithms.dijkstra import dijkstra
from backend.ds.graph import Graph


class TestBFS(unittest.TestCase):
    def test_prefers_fewer_edges_over_lower_weight(self):
        g = Graph()
        for _ in range(3):
            g.add_vertex()
        e_direct = g.add_edge(0, 2, weight=3)
        g.add_edge(0, 1, weight=1)
        g.add_edge(1, 2, weight=1)

        res_bfs = bfs(g, sources=[0], target=2)
        res_dij = dijkstra(g, sources=[0], target=2)

        self.assertTrue(res_bfs["reachable"])
        self.assertEqual(res_bfs["road_count"], 1)
        self.assertEqual(res_bfs["total_weight"], 3)
        self.assertEqual(res_bfs["vertices"], [0, 2])
        self.assertEqual(res_bfs["edges"], [e_direct.edge_id])

        self.assertEqual(res_dij["road_count"], 2)
        self.assertEqual(res_dij["total_weight"], 2)

    def test_multi_source_and_target_in_sources(self):
        g = Graph()
        for _ in range(5):
            g.add_vertex()
        g.add_edge(0, 1, weight=1)
        g.add_edge(1, 2, weight=1)
        e32 = g.add_edge(3, 2, weight=3)

        res = bfs(g, sources=[0, 3], target=2)
        self.assertTrue(res["reachable"])
        self.assertEqual(res["road_count"], 1)
        self.assertEqual(res["total_weight"], 3)
        self.assertEqual(res["vertices"], [3, 2])
        self.assertEqual(res["edges"], [e32.edge_id])

        res_same = bfs(g, sources=[0, 2], target=2)
        self.assertTrue(res_same["reachable"])
        self.assertEqual(res_same["road_count"], 0)
        self.assertEqual(res_same["total_weight"], 0)
        self.assertEqual(res_same["vertices"], [2])
        self.assertEqual(res_same["edges"], [])

    def test_skips_owned_edges_and_blocked_vertices(self):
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
        self.assertTrue(res["reachable"])
        self.assertEqual(res["road_count"], 3)
        self.assertEqual(res["total_weight"], 6)
        self.assertEqual(res["vertices"], [0, 4, 5, 3])
        self.assertEqual(res["edges"], [e04.edge_id, e45.edge_id, e53.edge_id])

        res_blocked_target = bfs(g, sources=[0], target=3, blocked_vertices={3})
        self.assertFalse(res_blocked_target["reachable"])
        self.assertIsNone(res_blocked_target["total_weight"])

    def test_unreachable_and_invalid_target(self):
        g = Graph()
        for _ in range(4):
            g.add_vertex()
        g.add_edge(0, 1, weight=1)
        g.add_edge(2, 3, weight=1)

        res = bfs(g, sources=[0], target=3)
        self.assertFalse(res["reachable"])
        self.assertEqual(res["edges"], [])
        self.assertEqual(res["road_count"], 0)
        self.assertIsNone(res["total_weight"])

        res_invalid = bfs(g, sources=[0], target=-1)
        self.assertFalse(res_invalid["reachable"])


if __name__ == "__main__":
    unittest.main()
