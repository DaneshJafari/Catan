import pytest
from backend.ds.hash_map import HashMap


def test_put_get_update_remove():
    hm = HashMap()
    hm.put((1, 2), 5)
    hm.put((1, 2), 9)
    assert hm.get((1, 2)) == 9
    assert len(hm) == 1
    assert hm.size() == 1
    hm.put("k", "v")
    assert hm.contains("k")
    assert "k" in hm
    assert hm.remove("k") == "v"
    assert not hm.contains("k")
    with pytest.raises(KeyError):
        hm.remove("k")


def test_forced_collision():
    hm = HashMap(capacity=4, hash_func=lambda x: 0)
    hm.put("a", 1)
    hm.put("b", 2)
    hm.put("c", 3)
    assert hm.get("a") == 1
    assert hm.get("b") == 2
    assert hm.get("c") == 3
    assert len(list(hm.items())) == 3


def test_rehash():
    hm = HashMap(capacity=4)
    for i in range(20):
        hm.put(i, i * 2)
    for i in range(20):
        assert hm.get(i) == i * 2
    assert hm.capacity() >= 8


def test_stress():
    hm = HashMap()
    n = 5000
    for i in range(n):
        hm.put(i, i)
    for i in range(n):
        assert hm.get(i) == i
    assert len(hm) == n
    assert hm.size() / hm.capacity() <= 1.0
