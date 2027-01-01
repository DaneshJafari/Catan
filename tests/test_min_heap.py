import random
import pytest
from backend.ds.min_heap import MinHeap


def test_empty_heap():
    heap = MinHeap(capacity=4)
    assert heap.is_empty()
    assert heap.size() == 0
    assert len(heap) == 0
    assert heap.is_valid_heap()

    with pytest.raises(IndexError):
        heap.peek()
    with pytest.raises(IndexError):
        heap.extract_min()


def test_invalid_capacity():
    with pytest.raises(ValueError):
        MinHeap(capacity=0)
    with pytest.raises(ValueError):
        MinHeap(capacity=-5)


def test_insert_peek_and_extract_min_sorted_order():
    heap = MinHeap(capacity=2)
    values = [20, 5, 15, 3, 11, 5, 1, 9]
    for v in values:
        heap.insert(v)
        assert heap.is_valid_heap()

    assert heap.size() == len(values)
    assert heap.peek() == 1

    extracted = [heap.extract_min() for _ in range(len(values))]
    assert extracted == sorted(values)
    assert heap.is_empty()


def test_dijkstra_style_tuples():
    heap = MinHeap()
    entries = [(6, "T"), (3, "A"), (1, "B"), (2, "C"), (3, "T"), (0, "S")]
    for e in entries:
        heap.insert(e)

    assert heap.extract_min() == (0, "S")
    assert heap.extract_min() == (1, "B")
    assert heap.extract_min() == (2, "C")
    assert heap.extract_min() == (3, "A")
    assert heap.extract_min() == (3, "T")
    assert heap.extract_min() == (6, "T")
    assert heap.is_empty()


def test_large_random_stress():
    rng = random.Random(42)
    values = [rng.randint(-1000, 1000) for _ in range(1000)]
    heap = MinHeap(capacity=4)
    for v in values:
        heap.insert(v)
    assert heap.is_valid_heap()
    assert heap.size() == 1000

    extracted = [heap.extract_min() for _ in range(1000)]
    assert extracted == sorted(values)
    assert heap.is_empty()
