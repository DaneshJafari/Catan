import os
import sys
import unittest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.algorithms.longest_road import find_longest_road
from backend.ds.graph import Graph


class TestLongestRoad(unittest.TestCase):
    def test_no_roads(self):
        g = Graph()
        for _ in range(4):
            g.add_vertex()
        g.add_edge(0, 1, weight=2, owner="p2")

        length, path = find_longest_road(g, "p1")
        self.assertEqual(length, 0)
        self.assertEqual(path, [])

    def test_simple_chain_ignores_weights(self):
        g = Graph()
        for _ in range(6):
            g.add_vertex()
        # Weights 1, 2, 3 must be ignored in longest road
        g.add_edge(0, 1, weight=3, owner="p1")
        g.add_edge(1, 2, weight=2, owner="p1")
        g.add_edge(2, 3, weight=1, owner="p1")
        g.add_edge(3, 4, weight=3, owner="p1")
        g.add_edge(4, 5, weight=2, owner="p1")

        length, path = find_longest_road(g, "p1")
        self.assertEqual(length, 5)
        self.assertEqual(len(set(path)), 5)

    def test_branching_and_disconnected_components(self):
        g = Graph()
        for _ in range(9):
            g.add_vertex()
        # Component 1: Y-shape around vertex 2 (arms of length 2, 2, 1 -> longest = 4)
        g.add_edge(0, 1, owner="p1")
        g.add_edge(1, 2, owner="p1")
        g.add_edge(2, 3, owner="p1")
        g.add_edge(3, 4, owner="p1")
        g.add_edge(2, 5, owner="p1")

        # Component 2: separate 2-edge chain
        g.add_edge(6, 7, owner="p1")
        g.add_edge(7, 8, owner="p1")

        length, path = find_longest_road(g, "p1")
        self.assertEqual(length, 4)
        self.assertEqual(len(set(path)), 4)

    def test_cycle_and_figure_six(self):
        g = Graph()
        for _ in range(8):
            g.add_vertex()
        # Hexagon cycle: 0-1-2-3-4-5-0 (6 edges)
        for i in range(6):
            g.add_edge(i, (i + 1) % 6, owner="p1")

        length, path = find_longest_road(g, "p1")
        self.assertEqual(length, 6)
        self.assertEqual(len(set(path)), 6)

        # Add a 2-edge tail: 0-6-7 -> figure-6 of total length 8
        g.add_edge(0, 6, owner="p1")
        g.add_edge(6, 7, owner="p1")

        length, path = find_longest_road(g, "p1")
        self.assertEqual(length, 8)
        self.assertEqual(len(set(path)), 8)

    def test_blocked_by_opponent_settlement(self):
        g = Graph()
        for _ in range(7):
            g.add_vertex()
        # 6-road chain: 0-1-2-3-4-5-6
        for i in range(6):
            g.add_edge(i, i + 1, owner="p1")

        # Opponent settlement at middle vertex 3 splits 6 into 3 and 3
        length, path = find_longest_road(g, "p1", blocked_vertices={3})
        self.assertEqual(length, 3)
        self.assertEqual(len(set(path)), 3)

        # Opponent settlement at endpoint 0 or 6 does NOT shorten the road
        length_end, _ = find_longest_road(g, "p1", blocked_vertices={0, 6})
        self.assertEqual(length_end, 6)

    def test_blocked_at_figure_six_junction(self):
        g = Graph()
        for _ in range(8):
            g.add_vertex()
        # Hexagon 0-1-2-3-4-5-0 + tail 0-6-7
        for i in range(6):
            g.add_edge(i, (i + 1) % 6, owner="p1")
        g.add_edge(0, 6, owner="p1")
        g.add_edge(6, 7, owner="p1")

        # Opponent settlement at junction 0 blocks crossing between tail and hexagon
        # Max road is still the 6-edge hexagon (starting & ending at 0), NOT 8
        length, path = find_longest_road(g, "p1", blocked_vertices={0})
        self.assertEqual(length, 6)
        self.assertEqual(len(set(path)), 6)


if __name__ == "__main__":
    unittest.main()
