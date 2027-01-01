class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self._head = None
        self._size = 0

    def is_empty(self):
        return self._head is None

    def size(self):
        return self._size

    def __len__(self):
        return self._size

    def insert(self, key, value):
        cur = self._head
        while cur is not None:
            if cur.key == key:
                cur.value = value
                return False
            cur = cur.next
        node = Node(key, value)
        node.next = self._head
        self._head = node
        self._size += 1
        return True

    def find(self, key):
        cur = self._head
        while cur is not None:
            if cur.key == key:
                return cur.value
            cur = cur.next
        return None

    def delete(self, key):
        cur = self._head
        prev = None
        while cur is not None:
            if cur.key == key:
                if prev is None:
                    self._head = cur.next
                else:
                    prev.next = cur.next
                self._size -= 1
                return True
            prev = cur
            cur = cur.next
        return False

    def contains(self, key):
        cur = self._head
        while cur is not None:
            if cur.key == key:
                return True
            cur = cur.next
        return False

    def __iter__(self):
        cur = self._head
        while cur is not None:
            yield (cur.key, cur.value)
            cur = cur.next
