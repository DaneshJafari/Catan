import random
import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from backend.ds.min_heap import MinHeap


class TestMinHeap(unittest.TestCase):
    def test_empty_heap(self):
        heap = MinHeap(capacity=4)
        self.assertTrue(heap.is_empty())
        self.assertEqual(heap.size(), 0)
        self.assertEqual(len(heap), 0)
        self.assertTrue(heap.is_valid_heap())

        with self.assertRaises(IndexError):
            heap.peek()
        with self.assertRaises(IndexError):
            heap.extract_min()

    def test_invalid_capacity(self):
        with self.assertRaises(ValueError):
            MinHeap(capacity=0)
        with self.assertRaises(ValueError):
            MinHeap(capacity=-5)

    def test_insert_peek_and_extract_min_sorted_order(self):
        heap = MinHeap(capacity=2)
        values = [20, 5, 15, 3, 11, 5, 1, 9]
        for v in values:
            heap.insert(v)
            self.assertTrue(heap.is_valid_heap())

        self.assertEqual(heap.size(), len(values))
        self.assertEqual(heap.peek(), 1)

        extracted = [heap.extract_min() for _ in range(len(values))]
        self.assertEqual(extracted, sorted(values))
        self.assertTrue(heap.is_empty())

    def test_dijkstra_style_tuples(self):
        heap = MinHeap()
        entries = [(6, "T"), (3, "A"), (1, "B"), (2, "C"), (3, "T"), (0, "S")]
        for e in entries:
            heap.insert(e)

        self.assertEqual(heap.extract_min(), (0, "S"))
        self.assertEqual(heap.extract_min(), (1, "B"))
        self.assertEqual(heap.extract_min(), (2, "C"))
        self.assertEqual(heap.extract_min(), (3, "A"))
        self.assertEqual(heap.extract_min(), (3, "T"))
        self.assertEqual(heap.extract_min(), (6, "T"))
        self.assertTrue(heap.is_empty())

    def test_large_random_stress(self):
        rng = random.Random(42)
        values = [rng.randint(-1000, 1000) for _ in range(1000)]
        heap = MinHeap(capacity=4)
        for v in values:
            heap.insert(v)
        self.assertTrue(heap.is_valid_heap())
        self.assertEqual(heap.size(), 1000)

        extracted = [heap.extract_min() for _ in range(1000)]
        self.assertEqual(extracted, sorted(values))
        self.assertTrue(heap.is_empty())


if __name__ == "__main__":
    unittest.main()
