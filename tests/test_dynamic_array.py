import os
import sys
import unittest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.ds.dynamic_array import DynamicArray


class TestDynamicArray(unittest.TestCase):
    def test_empty_and_invalid_capacity(self):
        arr = DynamicArray()
        self.assertTrue(arr.is_empty())
        self.assertEqual(arr.size(), 0)
        self.assertEqual(len(arr), 0)
        self.assertEqual(arr.capacity(), 8)

        with self.assertRaises(ValueError):
            DynamicArray(0)
        with self.assertRaises(ValueError):
            DynamicArray(-3)
        with self.assertRaises(IndexError):
            arr.get(0)
        with self.assertRaises(IndexError):
            arr.pop()

    def test_append_get_set_and_geometric_resize(self):
        arr = DynamicArray(capacity=2)
        self.assertEqual(arr.capacity(), 2)

        arr.append(10)
        arr.append(20)
        self.assertEqual(arr.capacity(), 2)

        arr.append(30)
        self.assertEqual(arr.capacity(), 4)
        self.assertEqual(arr.size(), 3)

        arr.append("wood")
        arr.append([1, 2])
        self.assertEqual(arr.capacity(), 8)
        self.assertEqual(arr.size(), 5)

        self.assertEqual(arr.get(0), 10)
        self.assertEqual(arr[3], "wood")
        self.assertEqual(arr[4], [1, 2])

        arr.set(1, 25)
        arr[2] = 35
        self.assertEqual(list(arr), [10, 25, 35, "wood", [1, 2]])

    def test_bounds_checking(self):
        arr = DynamicArray(capacity=8)
        arr.append("a")
        arr.append("b")

        with self.assertRaises(IndexError):
            arr.get(-1)
        with self.assertRaises(IndexError):
            arr.get(2)
        with self.assertRaises(IndexError):
            arr.set(-1, "x")
        with self.assertRaises(IndexError):
            arr.set(2, "x")

    def test_pop_extend_and_clear(self):
        arr = DynamicArray(capacity=2)
        arr.extend([1, 2, 3, 4])
        self.assertEqual(list(arr), [1, 2, 3, 4])
        self.assertEqual(arr.pop(), 4)
        self.assertEqual(arr.pop(), 3)
        self.assertEqual(arr.size(), 2)

        arr.clear()
        self.assertTrue(arr.is_empty())
        self.assertEqual(len(arr), 0)
        self.assertEqual(list(arr), [])

    def test_large_scale_append(self):
        arr = DynamicArray(capacity=1)
        n = 1000
        for i in range(n):
            arr.append(i)
        self.assertEqual(len(arr), n)
        self.assertGreaterEqual(arr.capacity(), n)
        for i in range(n):
            self.assertEqual(arr[i], i)


if __name__ == "__main__":
    unittest.main()
