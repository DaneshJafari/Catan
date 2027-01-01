from backend.algorithms.merge_sort import merge_sort


def test_empty_single_sorted_reverse():
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([1, 2, 3, 4]) == [1, 2, 3, 4]
    assert merge_sort([4, 3, 2, 1]) == [1, 2, 3, 4]


def test_negative_floats_custom_key():
    assert merge_sort([3.5, -1.2, 0.0, 2.0]) == [-1.2, 0.0, 2.0, 3.5]
    assert merge_sort([("b", 2), ("a", 1)], key=lambda x: x[1]) == [("a", 1), ("b", 2)]


def test_reverse_flag():
    assert merge_sort([1, 2, 3, 4], reverse=True) == [4, 3, 2, 1]
    assert merge_sort(["a", "b"], reverse=True) == ["b", "a"]


def test_stability():
    records = [("a", 1), ("b", 1), ("c", 1), ("d", 0)]
    out = merge_sort(records, key=lambda r: r[1])
    assert out == [("d", 0), ("a", 1), ("b", 1), ("c", 1)]


def test_stability_reverse():
    records = [("a", 1), ("b", 1), ("c", 0)]
    out = merge_sort(records, key=lambda r: r[1], reverse=True)
    assert out == [("a", 1), ("b", 1), ("c", 0)]


def test_immutability():
    original = [5, 3, 1, 2, 4]
    snapshot = list(original)
    merge_sort(original)
    assert original == snapshot


def test_dynamic_array_input():
    from backend.ds.dynamic_array import DynamicArray
    da = DynamicArray()
    for v in [3, 1, 2]:
        da.append(v)
    assert merge_sort(da) == [1, 2, 3]
    assert list(da) == [3, 1, 2]


def test_bounds():
    from backend.algorithms.binary_search import lower_bound, upper_bound, range_query
    arr = [1, 3, 3, 5, 7]
    assert lower_bound(arr, 3) == 1
    assert lower_bound(arr, 4) == 3
    assert lower_bound(arr, 10) == len(arr)
    assert upper_bound(arr, 3) == 3
    assert upper_bound(arr, 0) == 0
    assert upper_bound(arr, 9) == len(arr)


def test_range_query_edge_cases():
    from backend.algorithms.binary_search import range_query
    arr = [1, 3, 3, 5, 7]
    assert range_query(arr, 3, 3) == [3, 3]
    assert range_query(arr, 10, 20) == []
    assert range_query(arr, 7, 0) == []  # a > b
    assert range_query([], 0, 10) == []
    assert range_query(arr, 0, 0) == []
    assert range_query(arr, 0, 1) == [1]


def test_pipeline():
    from backend.algorithms.binary_search import range_query
    records = [("m", 10), ("n", 20), ("o", 30), ("p", 25)]
    sorted_records = merge_sort(records, key=lambda r: r[1])
    in_range = range_query(sorted_records, 15, 25, key=lambda r: r[1])
    assert in_range == [("n", 20), ("p", 25)]
    assert sorted_records == [("m", 10), ("n", 20), ("p", 25), ("o", 30)]  # input untouched


def test_range_query_dynamic_array():
    from backend.algorithms.binary_search import range_query
    from backend.ds.dynamic_array import DynamicArray
    da = DynamicArray()
    for v in [1, 3, 3, 5, 7]:
        da.append(v)
    result = range_query(da, 3, 5)
    assert isinstance(result, DynamicArray)
    assert list(result) == [3, 3, 5]
    assert list(range_query(da, 0, 0)) == []
    assert list(range_query(da, 7, 0)) == []  # a > b
    assert list(range_query(da, 10, 20)) == []  # outside range
    assert isinstance(range_query(da, 0, 0), DynamicArray)
    assert list(da) == [1, 3, 3, 5, 7]  # input untouched
