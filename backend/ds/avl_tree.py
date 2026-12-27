class AVLNode:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:

    def __init__(self):
        self._root = None
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def __len__(self):
        return self._size

    def _height(self, node):
        return node.height if node is not None else 0

    def _update_height(self, node):
        node.height = 1 + max(self._height(node.left), self._height(node.right))

    def _balance_factor(self, node):
        if node is None:
            return 0
        return self._height(node.left) - self._height(node.right)

    def _right_rotate(self, y):
        x = y.left
        t2 = x.right

        x.right = y
        y.left = t2

        self._update_height(y)
        self._update_height(x)
        return x

    def _left_rotate(self, x):
        y = x.right
        t2 = y.left

        y.left = x
        x.right = t2

        self._update_height(x)
        self._update_height(y)
        return y

    def _rebalance(self, node):
        self._update_height(node)
        bf = self._balance_factor(node)

        if bf > 1:
            if self._balance_factor(node.left) < 0:
                node.left = self._left_rotate(node.left)
            return self._right_rotate(node)

        if bf < -1:
            if self._balance_factor(node.right) > 0:
                node.right = self._right_rotate(node.right)
            return self._left_rotate(node)

        return node

    def search(self, key):
        curr = self._root
        while curr is not None:
            if key < curr.key:
                curr = curr.left
            elif key > curr.key:
                curr = curr.right
            else:
                return curr.value
        return None

    def contains(self, key):
        curr = self._root
        while curr is not None:
            if key < curr.key:
                curr = curr.left
            elif key > curr.key:
                curr = curr.right
            else:
                return True
        return False

    def insert(self, key, value=None):
        self._root, inserted = self._insert(self._root, key, value)
        if inserted:
            self._size += 1

    def _insert(self, node, key, value):
        if node is None:
            return AVLNode(key, value), True
        if key < node.key:
            node.left, inserted = self._insert(node.left, key, value)
        elif key > node.key:
            node.right, inserted = self._insert(node.right, key, value)
        else:
            node.value = value
            return node, False

        return self._rebalance(node), inserted

    def delete(self, key):
        self._root, deleted = self._delete(self._root, key)
        if deleted:
            self._size -= 1
        return deleted

    def _max_node(self, node):
        curr = node
        while curr.right is not None:
            curr = curr.right
        return curr

    def _min_node(self, node):
        curr = node
        while curr.left is not None:
            curr = curr.left
        return curr

    def _delete(self, node, key):
        if node is None:
            return None, False
        if key < node.key:
            node.left, deleted = self._delete(node.left, key)
        elif key > node.key:
            node.right, deleted = self._delete(node.right, key)
        else:
            deleted = True
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            pred = self._max_node(node.left)
            node.key = pred.key
            node.value = pred.value
            node.left, _ = self._delete(node.left, pred.key)
        if not deleted:
            return node, False
        return self._rebalance(node), True


    def min_item(self):
        if self._root is None:
            return None
        node = self._min_node(self._root)
        return (node.key, node.value)

    def max_item(self):
        if self._root is None:
            return None
        node = self._max_node(self._root)
        return (node.key, node.value)

    def top_k(self, k):
        if k <= 0 or self._root is None:
            return []
        result = []
        self._collect_top_k(self._root, k, result)
        return result

    def _collect_top_k(self, node, k, result):
        if node is None or len(result) >= k:
            return
        self._collect_top_k(node.left, k, result)
        if len(result) < k:
            result.append((node.key, node.value))
            self._collect_top_k(node.right, k, result)

    def range_query(self, low, high, key_fn=None):
        if low > high or self._root is None:
            return []
        result = []
        self._range_query(self._root, low, high, key_fn, result)
        return result

    def _range_query(self, node, low, high, key_fn, result):
        if node is None:
            return

        cmp_key = key_fn(node.key) if key_fn is not None else node.key

        if cmp_key >= low:
            self._range_query(node.left, low, high, key_fn, result)

        if low <= cmp_key <= high:
            result.append((node.key, node.value))

        if cmp_key <= high:
            self._range_query(node.right, low, high, key_fn, result)

    def inorder(self):
        result = []
        self._inorder(self._root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append((node.key, node.value))
        self._inorder(node.right, result)

    def is_balanced(self):
        ok, _ = self._check_invariants(self._root, None, None)
        return ok

    def _check_invariants(self, node, min_key, max_key):
        if node is None:
            return True, 0
        if min_key is not None and node.key <= min_key:
            return False, 0
        if max_key is not None and node.key >= max_key:
            return False, 0

        left_ok, lh = self._check_invariants(node.left, min_key, node.key)
        right_ok, rh = self._check_invariants(node.right, node.key, max_key)
        if not left_ok or not right_ok:
            return False, 0
        if abs(lh - rh) > 1:
            return False, 0
        expected_h = 1 + max(lh, rh)
        if node.height != expected_h:
            return False, 0
        return True, expected_h
