class DynamicArray:
    def __init__(self):
        self.capacity = 1
        self.size = 0
        self.data = self._make_array(self.capacity)

    def _make_array(self, capacity):
        return [None] * capacity

    def push_back(self, value):
        if self.size == self.capacity:
            self._resize(2 * self.capacity)
        self.data[self.size] = value
        self.size += 1

    def _resize(self, new_capacity):
        new_data = self._make_array(new_capacity)
        for i in range(self.size):
            new_data[i] = self.data[i]
        self.data = new_data
        self.capacity = new_capacity

    def __getitem__(self, index):
        if 0 <= index < self.size:
            return self.data[index]
        raise IndexError("Index out of bounds")

    def __setitem__(self, index, value):
        if 0 <= index < self.size:
            self.data[index] = value
        else:
            raise IndexError("Index out of bounds")

    def get_size(self):
        return self.size