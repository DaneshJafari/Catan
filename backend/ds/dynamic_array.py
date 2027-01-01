class DynamicArray:
    def __init__(self, capacity=8):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._capacity = capacity
        self._size = 0
        self._array = [None] * self._capacity

    def size(self):
        return self._size

    def __len__(self):
        return self._size

    def capacity(self):
        return self._capacity

    def is_empty(self):
        return self._size == 0

    def _check_index(self, index):
        if not isinstance(index, int):
            raise TypeError("index must be an int")
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")

    def get(self, index):
        self._check_index(index)
        return self._array[index]

    def __getitem__(self, index):
        return self.get(index)

    def set(self, index, value):
        self._check_index(index)
        self._array[index] = value

    def __setitem__(self, index, value):
        self.set(index, value)

    def append(self, value):
        if self._size == self._capacity:
            self.resize(2 * self._capacity)
        self._array[self._size] = value
        self._size += 1

    def pop(self):
        if self._size == 0:
            raise IndexError("pop from empty array")
        value = self._array[self._size - 1]
        self._array[self._size - 1] = None
        self._size -= 1
        return value

    def clear(self):
        self._array = [None] * self._capacity
        self._size = 0

    def resize(self, new_capacity):
        if new_capacity < self._size or new_capacity < 1:
            raise ValueError("new_capacity must be >= max(1, current size)")
        new_array = [None] * new_capacity
        for i in range(self._size):
            new_array[i] = self._array[i]
        self._array = new_array
        self._capacity = new_capacity

    def __iter__(self):
        for i in range(self._size):
            yield self._array[i]
