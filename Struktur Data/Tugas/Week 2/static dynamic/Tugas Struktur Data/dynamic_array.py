class DynamicArray:
   

    def __init__(self, capacity=1):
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

    def _grow(self):
        new_capacity = self._capacity * 2
        temp = [None] * new_capacity
        for i in range(self._size):
            temp[i] = self._data[i]
        self._data = temp
        self._capacity = new_capacity

    def _shrink(self):
        new_capacity = max(1, self._capacity // 2)
        if new_capacity < self._size:
            new_capacity = self._size
        temp = [None] * new_capacity
        for i in range(self._size):
            temp[i] = self._data[i]
        self._data = temp
        self._capacity = new_capacity

    def push_back(self, value):
        if self._size == self._capacity:
            self._grow()
        self._data[self._size] = value
        self._size += 1

    def pop_back(self):
        if self._size == 0:
            raise IndexError("array is empty")
        value = self._data[self._size - 1]
        self._data[self._size - 1] = None
        self._size -= 1
        if self._size > 0 and self._size <= self._capacity // 2:
            self._shrink()
        return value

    def insert_at(self, index, value):
        if not 0 <= index <= self._size:
            raise IndexError("index out of range")
        if self._size == self._capacity:
            self._grow()
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]
        self._data[index] = value
        self._size += 1

    def delete_at(self, index):
        if not 0 <= index < self._size:
            raise IndexError("index out of range")
        removed = self._data[index]
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1
        if self._size > 0 and self._size <= self._capacity // 2:
            self._shrink()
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
