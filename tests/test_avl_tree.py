from backend.ds.avl_tree import AVLTree


def test_empty_tree():
    tree = AVLTree()
    assert tree.is_empty()
    assert tree.size() == 0
    assert len(tree) == 0
    assert tree.search(10) is None
    assert not tree.contains(10)
    assert not tree.delete(10)
    assert tree.min_item() is None
    assert tree.max_item() is None
    assert tree.top_k(5) == []
    assert tree.range_query(0, 10) == []
    assert tree.is_balanced()


def test_rotations_ll_rr_lr_rl():
    for seq in ([30, 20, 10], [10, 20, 30], [30, 10, 20], [10, 30, 20]):
        tree = AVLTree()
        for k in seq:
            tree.insert(k, f"v{k}")
        assert tree.is_balanced()
        assert [k for k, _ in tree.inorder()] == [10, 20, 30]


def test_update_existing_key_does_not_increase_size():
    tree = AVLTree()
    tree.insert(5, "old")
    tree.insert(5, "new")
    assert tree.size() == 1
    assert tree.search(5) == "new"


def test_delete_all_cases_and_rebalance():
    tree = AVLTree()
    keys = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45]
    for k in keys:
        tree.insert(k, k * 10)
    assert tree.is_balanced()

    for removed in (10, 20, 50):
        assert tree.delete(removed)
        assert not tree.contains(removed)
        assert tree.is_balanced()

    assert not tree.delete(999)

    expected = sorted(k for k in keys if k not in {10, 20, 50})
    assert [k for k, _ in tree.inorder()] == expected
    assert tree.size() == len(expected)


def test_leaderboard_ordering_top_k_and_win_range():
    players = [
        ("p1", 5, 52),
        ("p2", 5, 60),
        ("p3", 8, 80),
        ("p4", 2, 30),
        ("p5", 5, 60),
        ("p6", 3, 40),
    ]
    tree = AVLTree()
    for pid, wins, score in players:
        tree.insert((-wins, -score, pid), {"id": pid, "wins": wins, "score": score})

    assert tree.is_balanced()

    _, best_val = tree.min_item()
    assert best_val["id"] == "p3"

    top3 = [val["id"] for _, val in tree.top_k(3)]
    assert top3 == ["p3", "p2", "p5"]

    in_range = tree.range_query(-5, -3, key_fn=lambda k: k[0])
    ids = [val["id"] for _, val in in_range]
    assert ids == ["p2", "p5", "p1", "p6"]

    assert tree.delete((-2, -30, "p4"))
    tree.insert((-10, -100, "p4"), {"id": "p4", "wins": 10, "score": 100})
    assert tree.min_item()[1]["id"] == "p4"
    assert tree.is_balanced()


def test_large_scale_balance():
    tree = AVLTree()
    for i in range(500):
        tree.insert(i, i)
    assert tree.size() == 500
    assert tree.is_balanced()

    for i in range(0, 500, 2):
        assert tree.delete(i)
    assert tree.size() == 250
    assert tree.is_balanced()
    assert [k for k, _ in tree.top_k(5)] == [1, 3, 5, 7, 9]
    assert [k for k, _ in tree.range_query(10, 20)] == [11, 13, 15, 17, 19]
