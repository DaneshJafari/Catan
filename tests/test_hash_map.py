import pytest
from backend.ds.hash_map import HashMap

def test_put_get_update():
    hm = HashMap()
    hm.put((1,2), 5)
    hm.put((1,2), 9)
    assert hm.get((1,2)) == 9
    assert len(hm) == 1
    hm.put("k", "v")
    assert hm.contains("k")
    hm.remove("k")
    assert not hm.contains("k")
    with pytest.raises(KeyError):
        hm.remove("k")

def test_forced_collision():
    def h(x):
        return 0
    hm = HashMap(capacity=4, hash_func=h)
    hm.put("a", 1)
    hm.put("b", 2)
    hm.put("c", 3)
    assert hm.get("a") == 1
    assert hm.get("b") == 2
    assert hm.get("c") == 3
    assert len(hm.keys()) == 3

def test_rehash():
    hm = HashMap(capacity=4)
    for i in range(20):
        hm.put(i, i*2)
    for i in range(20):
        assert hm.get(i) == i*2
    assert hm.capacity() >= 8

def test_stress():
    hm = HashMap()
    N = 5000
    for i in range(N):
        hm.put(i, i)
    for i in range(N):
        assert hm.get(i) == i
    assert len(hm) == N
    assert hm.load_factor() <= 1.0
