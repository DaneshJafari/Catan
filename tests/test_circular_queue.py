import pytest
from backend.ds.circular_queue import CircularQueue


def test_empty_queue_state():
    q = CircularQueue(max_size=4)
    assert q.is_empty()
    assert not q.is_full()
    assert q.size() == 0
    assert len(q) == 0

    with pytest.raises(IndexError):
        q.dequeue()
    with pytest.raises(IndexError):
        q.peek()


def test_invalid_max_size():
    with pytest.raises(ValueError):
        CircularQueue(max_size=0)
    with pytest.raises(ValueError):
        CircularQueue(max_size=-3)


def test_fifo_enqueue_peek_dequeue():
    q = CircularQueue(max_size=4)
    q.enqueue("A")
    q.enqueue("B")
    q.enqueue("C")

    assert not q.is_empty()
    assert q.size() == 3
    assert q.peek() == "A"

    assert q.dequeue() == "A"
    assert q.peek() == "B"
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"

    assert q.is_empty()
    assert q.size() == 0


def test_wrap_around_without_resize():
    q = CircularQueue(max_size=3)
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert q.is_full()

    assert q.dequeue() == 1
    assert q.dequeue() == 2
    q.enqueue(4)
    q.enqueue(5)

    assert q.is_full()
    assert q.size() == 3
    assert q.dequeue() == 3
    assert q.dequeue() == 4
    assert q.dequeue() == 5
    assert q.is_empty()


def test_resize_preserves_order_after_wrap_around():
    q = CircularQueue(max_size=3)
    q.enqueue("x1")
    q.enqueue("x2")
    q.enqueue("x3")
    assert q.dequeue() == "x1"
    assert q.dequeue() == "x2"

    q.enqueue("x4")
    q.enqueue("x5")
    assert q.is_full()

    q.enqueue("x6")
    q.enqueue("x7")

    assert q.size() == 5
    result = [q.dequeue() for _ in range(5)]
    assert result == ["x3", "x4", "x5", "x6", "x7"]
    assert q.is_empty()


def test_multiple_resizes_stress():
    q = CircularQueue(max_size=2)
    expected = list(range(100))
    for item in expected:
        q.enqueue(item)

    assert q.size() == 100
    actual = [q.dequeue() for _ in range(100)]
    assert actual == expected
    assert q.is_empty()


def test_reuse_after_becoming_empty():
    q = CircularQueue(max_size=2)
    q.enqueue(10)
    q.enqueue(20)
    assert q.dequeue() == 10
    assert q.dequeue() == 20
    assert q.is_empty()

    q.enqueue(30)
    assert q.size() == 1
    assert q.peek() == 30
    assert q.dequeue() == 30
    assert q.is_empty()
