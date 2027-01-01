from backend.algorithms.binary_search import (
    binary_search,
    lower_bound,
    range_search,
    upper_bound,
)
from backend.algorithms.merge_sort import merge_sort
from backend.ds.dynamic_array import DynamicArray


def test_merge_sort_basic_and_non_mutating():
    original = [5, 2, 9, 1, 5, 6]
    sorted_asc = merge_sort(original)
    sorted_desc = merge_sort(original, reverse=True)

    assert original == [5, 2, 9, 1, 5, 6]
    assert sorted_asc == [1, 2, 5, 5, 6, 9]
    assert sorted_desc == [9, 6, 5, 5, 2, 1]

    assert merge_sort([]) == []
    assert merge_sort([42]) == [42]
    assert merge_sort([3.5, -1.2, 0.0, 2.0]) == [-1.2, 0.0, 2.0, 3.5]


def test_merge_sort_stability_on_match_reports():
    matches = DynamicArray()
    matches.append({"id": "m1", "end_time": 300, "duration": 120})
    matches.append({"id": "m2", "end_time": 100, "duration": 90})
    matches.append({"id": "m3", "end_time": 200, "duration": 120})
    matches.append({"id": "m4", "end_time": 400, "duration": 120})
    matches.append({"id": "m5", "end_time": 150, "duration": 90})

    by_duration = merge_sort(matches, key=lambda m: m["duration"])
    assert [m["id"] for m in by_duration] == ["m2", "m5", "m1", "m3", "m4"]

    by_duration_desc = merge_sort(matches, key=lambda m: m["duration"], reverse=True)
    assert [m["id"] for m in by_duration_desc] == ["m1", "m3", "m4", "m2", "m5"]


def test_binary_search_bounds_and_time_range():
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

    assert lower_bound(sorted_matches, 200, key=key_fn) == 2
    assert upper_bound(sorted_matches, 200, key=key_fn) == 4
    assert binary_search(sorted_matches, 300, key=key_fn) == 4
    assert binary_search(sorted_matches, 999, key=key_fn) == -1

    in_range = range_search(sorted_matches, 150, 300, key=key_fn)
    assert [m["id"] for m in in_range] == ["m6", "m3", "m4", "m1"]

    exact = range_search(sorted_matches, 200, 200, key=key_fn)
    assert [m["id"] for m in exact] == ["m3", "m4"]

    assert range_search(sorted_matches, 500, 600, key=key_fn) == []
    assert range_search(sorted_matches, 300, 100, key=key_fn) == []
    assert range_search([], 100, 200, key=key_fn) == []
