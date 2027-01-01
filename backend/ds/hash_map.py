from .linked_list import SinglyLinkedList

class HashMap:
    def __init__(self, capacity=8, load_factor=0.75, hash_func=None):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        if not (0 < load_factor <= 1):
            raise ValueError("load_factor must be in (0, 1]")
        self._capacity = capacity
        self._load_factor = load_factor
        self._hash_func = hash_func or hash
        self._buckets = [None] * capacity
        self._size = 0

    def _bucket_index(self, key):
        return self._hash_func(key) % self._capacity

    def size(self):
        return self._size

    def __len__(self):
        return self._size

    def capacity(self):
        return self._capacity

    def put(self, key, value):
        idx = self._bucket_index(key)
        if self._buckets[idx] is None:
            self._buckets[idx] = SinglyLinkedList()
        inserted = self._buckets[idx].insert(key, value)
        if not inserted:
            return
        self._size += 1
        if self._size > self._capacity * self._load_factor:
            self.rehash(self._capacity * 2)

    def get(self, key, default=None):
        idx = self._bucket_index(key)
        bucket = self._buckets[idx]
        if bucket is None or not bucket.contains(key):
            return default
        return bucket.find(key)

    def contains(self, key):
        idx = self._bucket_index(key)
        bucket = self._buckets[idx]
        return bucket is not None and bucket.contains(key)

    def __contains__(self, key):
        return self.contains(key)

    def remove(self, key):
        idx = self._bucket_index(key)
        bucket = self._buckets[idx]
        if bucket is None or not bucket.contains(key):
            raise KeyError(key)
        value = bucket.find(key)
        bucket.delete(key)
        self._size -= 1
        return value

    def rehash(self, new_capacity=None):
        if new_capacity is None:
            new_capacity = self._capacity * 2
        if new_capacity < self._size:
            raise ValueError("new_capacity must be >= current size")
        new_buckets = [None] * new_capacity
        for bucket in self._buckets:
            if bucket is None:
                continue
            for key, value in bucket:
                idx = self._hash_func(key) % new_capacity
                if new_buckets[idx] is None:
                    new_buckets[idx] = SinglyLinkedList()
                new_buckets[idx].insert(key, value)
        self._buckets = new_buckets
        self._capacity = new_capacity

    def items(self):
        for bucket in self._buckets:
            if bucket is not None:
                yield from bucket
