class CircularQueue:
    def __init__(self, max_size=8):
        if max_size < 1:
            raise ValueError("max_size must be at least 1")
        self.Maxsize = max_size + 1
        self.queue = [None] * self.Maxsize
        self.front = 0
        self.rear = 0

    def is_full(self):
        return self.size() == self.Maxsize - 1

    def is_empty(self):
        return self.front == self.rear

    def size(self):
        return (self.rear - self.front + self.Maxsize) % self.Maxsize

    def __len__(self):
        return self.size()

    def enqueue(self, item):
        if self.is_full():
            self.resize()
        self.queue[self.rear] = item
        self.rear = (self.rear + 1) % self.Maxsize

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        item = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.Maxsize
        return item

    def peek(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.queue[self.front]

    def resize(self):
        current_size = self.size()
        new_size = self.Maxsize * 2
        new_queue = [None] * new_size
        for i in range(current_size):
            new_queue[i] = self.queue[(self.front + i) % self.Maxsize]
        self.queue = new_queue
        self.front = 0
        self.rear = current_size
        self.Maxsize = new_size 