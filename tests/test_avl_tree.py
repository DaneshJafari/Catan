import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from backend.ds.avl_tree import AVLTree


class TestAVLTree(unittest.TestCase):
    def test_empty_tree(self):
        tree = AVLTree()
        self.assertTrue(tree.is_empty())
        self.assertEqual(tree.size(), 0)
        self.assertEqual(len(tree), 0)
        self.assertIsNone(tree.search(10))
        self.assertFalse(tree.contains(10))
        self.assertFalse(tree.delete(10))
        self.assertIsNone(tree.min_item())
        self.assertIsNone(tree.max_item())
        self.assertEqual(tree.top_k(5), [])
        self.assertEqual(tree.range_query(0, 10), [])
        self.assertTrue(tree.is_balanced())

    def test_rotations_ll_rr_lr_rl(self):
        t_ll = AVLTree()
        for k in [30, 20, 10]:
            t_ll.insert(k, f"v{k}")
        self.assertTrue(t_ll.is_balanced())
        self.assertEqual([k for k, _ in t_ll.inorder()], [10, 20, 30])

        t_rr = AVLTree()
        for k in [10, 20, 30]:
            t_rr.insert(k, f"v{k}")
        self.assertTrue(t_rr.is_balanced())
        self.assertEqual([k for k, _ in t_rr.inorder()], [10, 20, 30])

        t_lr = AVLTree()
        for k in [30, 10, 20]:
            t_lr.insert(k, f"v{k}")
        self.assertTrue(t_lr.is_balanced())
        self.assertEqual([k for k, _ in t_lr.inorder()], [10, 20, 30])

        t_rl = AVLTree()
        for k in [10, 30, 20]:
            t_rl.insert(k, f"v{k}")
        self.assertTrue(t_rl.is_balanced())
        self.assertEqual([k for k, _ in t_rl.inorder()], [10, 20, 30])

    def test_update_existing_key_does_not_increase_size(self):
        tree = AVLTree()
        tree.insert(5, "old")
        tree.insert(5, "new")
        self.assertEqual(tree.size(), 1)
        self.assertEqual(tree.search(5), "new")

    def test_delete_all_cases_and_rebalance(self):
        tree = AVLTree()
        keys = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
        for k in keys:
            tree.insert(k, k * 10)
        self.assertTrue(tree.is_balanced())

        self.assertTrue(tree.delete(10))
        self.assertFalse(tree.contains(10))
        self.assertTrue(tree.is_balanced())

        self.assertTrue(tree.delete(20))
        self.assertFalse(tree.contains(20))
        self.assertTrue(tree.is_balanced())

        self.assertTrue(tree.delete(50))
        self.assertFalse(tree.contains(50))
        self.assertTrue(tree.is_balanced())

        self.assertFalse(tree.delete(999))

        expected = sorted(k for k in keys if k not in {10, 20, 50})
        self.assertEqual([k for k, _ in tree.inorder()], expected)
        self.assertEqual(tree.size(), len(expected))

    def test_leaderboard_ordering_top_k_and_win_range(self):
        players = [
            ("p1", 5, 52),
            ("p2", 5, 60),
            ("p3", 8, 80),
            ("p4", 2, 30),
            ("p5", 5, 60),
            ("p6", 3, 40),
        ]
        tree = AVLTree()
        for pid, wins, score in players:
            tree.insert((-wins, -score, pid), {"id": pid, "wins": wins, "score": score})

        self.assertTrue(tree.is_balanced())

        best_key, best_val = tree.min_item()
        self.assertEqual(best_val["id"], "p3")

        top3 = [val["id"] for _, val in tree.top_k(3)]
        self.assertEqual(top3, ["p3", "p2", "p5"])

        in_range = tree.range_query(-5, -3, key_fn=lambda k: k[0])
        ids = [val["id"] for _, val in in_range]
        self.assertEqual(ids, ["p2", "p5", "p1", "p6"])

        self.assertTrue(tree.delete((-2, -30, "p4")))
        tree.insert((-10, -100, "p4"), {"id": "p4", "wins": 10, "score": 100})
        self.assertEqual(tree.min_item()[1]["id"], "p4")
        self.assertTrue(tree.is_balanced())

    def test_large_scale_balance(self):
        tree = AVLTree()
        for i in range(500):
            tree.insert(i, i)
        self.assertEqual(tree.size(), 500)
        self.assertTrue(tree.is_balanced())

        for i in range(0, 500, 2):
            self.assertTrue(tree.delete(i))
        self.assertEqual(tree.size(), 250)
        self.assertTrue(tree.is_balanced())
        self.assertEqual([k for k, _ in tree.top_k(5)], [1, 3, 5, 7, 9])
        self.assertEqual([k for k, _ in tree.range_query(10, 20)], [11, 13, 15, 17, 19])


if __name__ == "__main__":
    unittest.main()
