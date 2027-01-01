import pytest
from backend.ds.linked_list import SinglyLinkedList

def test_insert_update():
    ll = SinglyLinkedList()
    assert ll.insert("a", 1) is True
    assert ll.insert("a", 2) is False
    assert ll.find("a") == 2
    assert ll.size() == 1

def test_delete_head_middle_tail_missing():
    ll = SinglyLinkedList()
    for k in [1, 2, 3]:
        ll.insert(k, k)
    assert ll.delete(1) is True
    assert ll.delete(99) is False
    assert ll.delete(3) is True
    assert ll.delete(2) is True
    assert ll.is_empty()

def test_contains_iter():
    ll = SinglyLinkedList()
    ll.insert("x", 10)
    assert ll.contains("x")
    assert not ll.contains("y")
    assert list(ll) == [("x", 10)]
