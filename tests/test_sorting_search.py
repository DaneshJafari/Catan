import os
import sys
import unittest

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.algorithms.binary_search import (
    binary_search,
    lower_bound,
    range_search,
    upper_bound,
)
from backend.algorithms.merge_sort import merge_sort
from backend.ds.dynamic_array import DynamicArray


class TestSortingAndSearch(unittest.TestCase):
    def test_merge_sort_basic_and_non_mutating(self):
        original = [5, 2, 9, 1, 5, 6]
        sorted_asc = merge_sort(original)
        sorted_desc = merge_sort(original, reverse=True)

        self.assertEqual(original, [5, 2, 9, 1, 5, 6])  # original untouched
        self.assertEqual(sorted_asc, [1, 2, 5, 5, 6, 9])
        self.assertEqual(sorted_desc, [9, 6, 5, 5, 2, 1])

        self.assertEqual(merge_sort([]), [])
        self.assertEqual(merge_sort([42]), [42])

    def test_merge_sort_stability_on_match_reports(self):
        # Multiple matches with the same duration: original order must be preserved
        matches = DynamicArray()
        matches.append({"id": "m1", "end_time": 300, "duration": 120})
        matches.append({"id": "m2", "end_time": 100, "duration": 90})
        matches.append({"id": "m3", "end_time": 200, "duration": 120})
        matches.append({"id": "m4", "end_time": 400, "duration": 120})
        matches.append({"id": "m5", "end_time": 150, "duration": 90})

        by_duration = merge_sort(matches, key=lambda m: m["duration"])
        self.assertEqual(
            [m["id"] for m in by_duration],
            ["m2", "m5", "m1", "m3", "m4"],
        )

        # Descending stability check: m1, m3, m4 keep relative order; m2 before m5
        by_duration_desc = merge_sort(matches, key=lambda m: m["duration"], reverse=True)
        self.assertEqual(
            [m["id"] for m in by_duration_desc],
            ["m1", "m3", "m4", "m2", "m5"],
        )

    def test_binary_search_bounds_and_time_range(self):
        matches = [
            {"id": "m1", "end_time": 300},
            {"id": "m2", "end_time": 100},
            {"id": "m3", "end_time": 200},
            {"id": "m4", "end_time": 200},
            {"id": "m5", "end_time": 450},
            {"id": "m6", "end_time": 150},
        ]
        sorted_matches = merge_sort(matches, key=lambda m: m["end_time"])
        key_fn = lambda m: m["end_time"]

        # end_times: [100, 150, 200, 200, 300, 450]
        self.assertEqual(lower_bound(sorted_matches, 200, key=key_fn), 2)
        self.assertEqual(upper_bound(sorted_matches, 200, key=key_fn), 4)
        self.assertEqual(binary_search(sorted_matches, 300, key=key_fn), 4)
        self.assertEqual(binary_search(sorted_matches, 999, key=key_fn), -1)

        # Time range [150, 300] -> m6 (150), m3 (200), m4 (200), m1 (300)
        in_range = range_search(sorted_matches, 150, 300, key=key_fn)
        self.assertEqual([m["id"] for m in in_range], ["m6", "m3", "m4", "m1"])

        # Empty / out-of-range / invalid bounds
        self.assertEqual(range_search(sorted_matches, 500, 600, key=key_fn), [])
        self.assertEqual(range_search(sorted_matches, 300, 100, key=key_fn), [])
        self.assertEqual(range_search([], 100, 200, key=key_fn), [])


if __name__ == "__main__":
    unittest.main()
