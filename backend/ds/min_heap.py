class MinHeap:

    def __init__(self, capacity=16):
        if capacity < 1:
            raise ValueError("capacity must be at least 1")
        self._capacity = capacity
        self._data = [None] * self._capacity
        self._size = 0

    def is_empty(self):
        return self._size == 0

    def size(self):
        return self._size

    def __len__(self):
        return self._size

    def peek(self):
        if self.is_empty():
            raise IndexError("Heap is empty")
        return self._data[0]

    def insert(self, item):
        if self._size == self._capacity:
            self._resize(self._capacity * 2)
        self._data[self._size] = item
        self._sift_up(self._size)
        self._size += 1

    def extract_min(self):
        if self.is_empty():
            raise IndexError("Heap is empty")

        min_item = self._data[0]
        last_index = self._size - 1
        self._data[0] = self._data[last_index]
        self._data[last_index] = None
        self._size -= 1

        if self._size > 0:
            self._sift_down(0)

        return min_item

    def _sift_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self._data[index] < self._data[parent]:
                self._data[index], self._data[parent] = (
                    self._data[parent],
                    self._data[index],
                )
                index = parent
            else:
                break

    def _sift_down(self, index):
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < self._size and self._data[left] < self._data[smallest]:
                smallest = left
            if right < self._size and self._data[right] < self._data[smallest]:
                smallest = right

            if smallest != index:
                self._data[index], self._data[smallest] = (
                    self._data[smallest],
                    self._data[index],
                )
                index = smallest
            else:
                break

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self._capacity = new_capacity

    def is_valid_heap(self):
        for i in range(self._size):
            left = 2 * i + 1
            right = 2 * i + 2
            if left < self._size and self._data[i] > self._data[left]:
                return False
            if right < self._size and self._data[i] > self._data[right]:
                return False
        return True
