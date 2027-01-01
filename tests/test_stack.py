import pytest
from backend.ds.stack import Stack

def test_lifo():
    s = Stack()
    for i in range(5):
        s.push(i)
    assert len(s) == 5
    assert s.pop() == 4
    assert s.peek() == 3
    assert len(s) == 4  # peek does not mutate
    assert list(s._data[:5])[:4] == [0, 1, 2, 3]

def test_empty_exceptions():
    s = Stack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()

def test_max_capacity_overflow():
    s = Stack(max_capacity=3)
    s.push(1); s.push(2); s.push(3)
    with pytest.raises(OverflowError):
        s.push(4)
    assert len(s) == 3

def test_unbounded_growth():
    s = Stack(capacity=2)
    for i in range(1000):
        s.push(i)
    assert s.pop() == 999
    assert len(s) == 999

def test_deck_simulation():
    deck = Stack(max_capacity=25)
    cards = [f"Card{i}" for i in range(25)]
    for c in cards:
        deck.push(c)
    drawn = []
    while not deck.is_empty():
        drawn.append(deck.pop())
    assert len(drawn) == 25
    assert drawn == list(reversed(cards))  # LIFO: last pushed drawn first
