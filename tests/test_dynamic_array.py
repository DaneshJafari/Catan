import pytest
from backend.ds.dynamic_array import DynamicArray

def test_empty():
    da = DynamicArray()
    assert da.is_empty()
    assert len(da) == 0
    assert da.size() == 0
    with pytest.raises(IndexError):
        da.get(0)
    with pytest.raises(IndexError):
        da.pop()

def test_append_resize_order():
    da = DynamicArray(2)
    for i in range(10):
        da.append(i)
    assert list(da) == list(range(10))
    assert da.capacity() >= 10

def test_get_set():
    da = DynamicArray()
    da.append(5)
    da.set(0, 99)
    assert da.get(0) == 99
    assert da[0] == 99
    da[0] = 7
    assert da[0] == 7
    with pytest.raises(IndexError):
        da.get(5)
    with pytest.raises(IndexError):
        da.set(5, 1)

def test_pop():
    da = DynamicArray()
    da.append(1); da.append(2)
    assert da.pop() == 2
    assert da.pop() == 1
    with pytest.raises(IndexError):
        da.pop()

def test_copy_independence():
    da = DynamicArray()
    da.append(1); da.append(2)
    c = da.copy()
    c.append(3)
    assert list(da) == [1, 2]
    assert list(c) == [1, 2, 3]

def test_iter_repr():
    da = DynamicArray()
    da.append("a")
    assert repr(da).startswith("DynamicArray")
    assert list(da) == ["a"]
