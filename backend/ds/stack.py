class Stack:
    def __init__(self, capacity=8):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._capacity = capacity
        self._data = [None] * self._capacity
        self._top = 0

    def is_empty(self):
        return self._top == 0

    def size(self):
        return self._top

    def __len__(self):
        return self._top

    def push(self, item):
        if self._top == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._top] = item
        self._top += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        self._top -= 1
        value = self._data[self._top]
        self._data[self._top] = None
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data[self._top - 1]

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._top):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity
