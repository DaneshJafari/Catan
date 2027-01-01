import sys
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from backend.ds.circular_queue import CircularQueue


class TestCircularQueue(unittest.TestCase):
    def test_empty_queue_state(self):
        q = CircularQueue(max_size=4)
        self.assertTrue(q.is_empty())
        self.assertFalse(q.is_full())
        self.assertEqual(q.size(), 0)
        self.assertEqual(len(q), 0)

        with self.assertRaises(IndexError):
            q.dequeue()
        with self.assertRaises(IndexError):
            q.peek()

    def test_invalid_max_size(self):
        with self.assertRaises(ValueError):
            CircularQueue(max_size=0)
        with self.assertRaises(ValueError):
            CircularQueue(max_size=-3)

    def test_fifo_enqueue_peek_dequeue(self):
        q = CircularQueue(max_size=4)
        q.enqueue("A")
        q.enqueue("B")
        q.enqueue("C")

        self.assertFalse(q.is_empty())
        self.assertEqual(q.size(), 3)
        self.assertEqual(q.peek(), "A")

        self.assertEqual(q.dequeue(), "A")
        self.assertEqual(q.peek(), "B")
        self.assertEqual(q.dequeue(), "B")
        self.assertEqual(q.dequeue(), "C")

        self.assertTrue(q.is_empty())
        self.assertEqual(q.size(), 0)

    def test_wrap_around_without_resize(self):
        q = CircularQueue(max_size=3)
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        self.assertTrue(q.is_full())

        self.assertEqual(q.dequeue(), 1)
        self.assertEqual(q.dequeue(), 2)
        q.enqueue(4)
        q.enqueue(5)

        self.assertTrue(q.is_full())
        self.assertEqual(q.size(), 3)
        self.assertEqual(q.dequeue(), 3)
        self.assertEqual(q.dequeue(), 4)
        self.assertEqual(q.dequeue(), 5)
        self.assertTrue(q.is_empty())

    def test_resize_preserves_order_after_wrap_around(self):
        q = CircularQueue(max_size=3)
        q.enqueue("x1")
        q.enqueue("x2")
        q.enqueue("x3")
        self.assertEqual(q.dequeue(), "x1")
        self.assertEqual(q.dequeue(), "x2")

        q.enqueue("x4")
        q.enqueue("x5")
        self.assertTrue(q.is_full())

        q.enqueue("x6")
        q.enqueue("x7")

        self.assertEqual(q.size(), 5)
        result = [q.dequeue() for _ in range(5)]
        self.assertEqual(result, ["x3", "x4", "x5", "x6", "x7"])
        self.assertTrue(q.is_empty())

    def test_multiple_resizes_stress(self):
        q = CircularQueue(max_size=2)
        expected = list(range(100))
        for item in expected:
            q.enqueue(item)

        self.assertEqual(q.size(), 100)
        actual = [q.dequeue() for _ in range(100)]
        self.assertEqual(actual, expected)
        self.assertTrue(q.is_empty())

    def test_reuse_after_becoming_empty(self):
        q = CircularQueue(max_size=2)
        q.enqueue(10)
        q.enqueue(20)
        self.assertEqual(q.dequeue(), 10)
        self.assertEqual(q.dequeue(), 20)
        self.assertTrue(q.is_empty())

        q.enqueue(30)
        self.assertEqual(q.size(), 1)
        self.assertEqual(q.peek(), 30)
        self.assertEqual(q.dequeue(), 30)
        self.assertTrue(q.is_empty())


if __name__ == "__main__":
    unittest.main()
