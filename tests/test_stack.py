import pytest
from backend.ds.stack import Stack


def test_lifo():
    s = Stack()
    for i in range(5):
        s.push(i)
    assert s.size() == 5
    assert len(s) == 5
    assert s.pop() == 4
    assert s.peek() == 3
    assert len(s) == 4


def test_empty_and_invalid_capacity():
    s = Stack()
    assert s.is_empty()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()
    with pytest.raises(ValueError):
        Stack(capacity=0)


def test_dynamic_growth():
    s = Stack(capacity=2)
    for i in range(1000):
        s.push(i)
    assert s.pop() == 999
    assert len(s) == 999


def test_deck_simulation():
    deck = Stack(capacity=25)
    cards = [f"Card{i}" for i in range(25)]
    for c in cards:
        deck.push(c)
    drawn = []
    while not deck.is_empty():
        drawn.append(deck.pop())
    assert len(drawn) == 25
    assert drawn == list(reversed(cards))
