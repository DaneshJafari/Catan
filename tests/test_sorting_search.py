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
