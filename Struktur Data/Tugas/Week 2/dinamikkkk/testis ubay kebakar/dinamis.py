class DynamicArray:
    def __init__(self, capacity: int = 1, element_type: type = int):
        if not isinstance(capacity, int):
            raise TypeError("capacity must integer")
        if capacity < 1:
            raise ValueError("capacity must >= 1")
        if not isinstance(element_type, type):
            raise TypeError("element_type must be a type.")

        self._capacity = capacity
        self._size = 0
        self._element_type = element_type
        self._data = [None] * capacity

    def _validate_index(self, index: int, allow_end: bool = False) -> None:
        if not isinstance(index, int):
            raise TypeError("index must be an integer.")
        upper_bound = self._size if allow_end else self._size - 1
        if index < 0 or index > upper_bound:
            if allow_end:
                raise IndexError(f"index out of range: valid range is 0..{self._size}")
            raise IndexError(f"index out of range: valid range is 0..{self._size - 1}")

    def _validate_value_type(self, value) -> None:
        if not isinstance(value, self._element_type):
            expected = self._element_type.__name__
            actual = type(value).__name__
            raise TypeError(f"value must be of type {expected}, got {actual}.")

    def getSize(self) -> int:
        return self._size

    def getCapacity(self) -> int:
        return self._capacity

    def isEmpty(self) -> bool:
        return self._size == 0

    def at(self, index: int):
        self._validate_index(index)
        return self._data[index]

    def setAt(self, index: int, value) -> None:
        self._validate_index(index)
        self._validate_value_type(value)
        self._data[index] = value

    def growArray(self) -> None:
        new_capacity = self._capacity * 2
        temp = [None] * new_capacity
        for i in range(self._size):
            temp[i] = self._data[i]
        self._data = temp
        self._capacity = new_capacity

    def shrinkArray(self) -> None:
        new_capacity = max(self._size, 1)
        if new_capacity == self._capacity:
            return

        temp = [None] * new_capacity
        for i in range(self._size):
            temp[i] = self._data[i]
        self._data = temp
        self._capacity = new_capacity

    def push_back(self, value) -> None:
        self._validate_value_type(value)
        if self._size == self._capacity:
            self.growArray()
        self._data[self._size] = value
        self._size += 1

    def pop_back(self):
        if self.isEmpty():
            raise IndexError("cannot pop from an empty dynamicArray.")

        last_index = self._size - 1
        value = self._data[last_index]
        self._data[last_index] = None
        self._size -= 1

        if self._size == self._capacity // 2:
            self.shrinkArray()
        return value

    def insertAt(self, index: int, value) -> None:
        self._validate_index(index, allow_end=True)
        self._validate_value_type(value)

        if self._size == self._capacity:
            self.growArray()

        for i in range(self._size - 1, index - 1, -1):
            self._data[i + 1] = self._data[i]
        self._data[index] = value
        self._size += 1

    def deleteAt(self, index: int):
        self._validate_index(index)
        removed = self._data[index]

        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]
        self._data[self._size - 1] = None
        self._size -= 1

        if self._size == self._capacity // 2:
            self.shrinkArray()
        return removed

    def search(self, key) -> int:
        for i in range(self._size):
            if self._data[i] == key:
                return i
        return -1

    def to_list(self) -> list:
        return self._data[: self._size]

    def printArrayDetails(self) -> None:
        print(f"elements of array : {self.to_list()}")
        print(f"no of elements in array : {self._size}, capacity of array : {self._capacity}")

    def __str__(self) -> str:
        return str(self.to_list())
