import pytest
from backend.ds.dynamic_array import DynamicArray


def test_empty_and_invalid_capacity():
    arr = DynamicArray()
    assert arr.is_empty()
    assert arr.size() == 0
    assert len(arr) == 0
    assert arr.capacity() == 8

    with pytest.raises(ValueError):
        DynamicArray(0)
    with pytest.raises(ValueError):
        DynamicArray(-3)
    with pytest.raises(IndexError):
        arr.get(0)
    with pytest.raises(IndexError):
        arr.pop()


def test_append_get_set_and_geometric_resize():
    arr = DynamicArray(capacity=2)
    assert arr.capacity() == 2

    arr.append(10)
    arr.append(20)
    assert arr.capacity() == 2

    arr.append(30)
    assert arr.capacity() == 4
    assert arr.size() == 3

    arr.append("wood")
    arr.append([1, 2])
    assert arr.capacity() == 8
    assert arr.size() == 5

    assert arr.get(0) == 10
    assert arr[3] == "wood"
    assert arr[4] == [1, 2]

    arr.set(1, 25)
    arr[2] = 35
    assert list(arr) == [10, 25, 35, "wood", [1, 2]]


def test_bounds_checking():
    arr = DynamicArray(capacity=8)
    arr.append("a")
    arr.append("b")

    with pytest.raises(IndexError):
        arr.get(-1)
    with pytest.raises(IndexError):
        arr.get(2)
    with pytest.raises(IndexError):
        arr.set(-1, "x")
    with pytest.raises(IndexError):
        arr.set(2, "x")
    with pytest.raises(TypeError):
        arr.get("0")


def test_pop_and_clear():
    arr = DynamicArray(capacity=2)
    for x in (1, 2, 3, 4):
        arr.append(x)
    assert list(arr) == [1, 2, 3, 4]
    assert arr.pop() == 4
    assert arr.pop() == 3
    assert arr.size() == 2

    arr.clear()
    assert arr.is_empty()
    assert len(arr) == 0
    assert list(arr) == []


def test_large_scale_append():
    arr = DynamicArray(capacity=1)
    n = 1000
    for i in range(n):
        arr.append(i)
    assert len(arr) == n
    assert arr.capacity() >= n
    for i in range(n):
        assert arr[i] == i
