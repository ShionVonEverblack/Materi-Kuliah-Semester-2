class StaticArray:
    

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be > 0")
        self._capacity = capacity
        self._size = 0
        self._data = [None] * capacity

    def __len__(self):
        return self._size

    @property
    def capacity(self):
        return self._capacity

    def append(self, value):
        if self._size >= self._capacity:
            raise OverflowError("array is full")
        self._data[self._size] = value
        self._size += 1

    def insert_at(self, index, value):
        if not 0 <= index <= self._size:
            raise IndexError("index out of range")
        if self._size >= self._capacity:
            raise OverflowError("array is full")
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def remove_at(self, index):
        if not 0 <= index < self._size:
            raise IndexError("index out of range")
        removed = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        return removed

    def search(self, key):
        for i in range(self._size):
            if self._data[i] == key:
                return i
        return -1

    def __getitem__(self, index):
        if not 0 <= index < self._size:
            raise IndexError("index out of range")
        return self._data[index]

    def __setitem__(self, index, value):
        if not 0 <= index < self._size:
            raise IndexError("index out of range")
        self._data[index] = value

    def __str__(self):
        return str(self._data[: self._size])
