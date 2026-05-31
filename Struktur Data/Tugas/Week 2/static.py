import ctypes
from typing import Any, Iterable, Optional, Type


class StaticArray:
    """
    Static array dengan kapasitas tetap (mirip C++ raw array + logical size).
    Operasi tambah/hapus dilakukan dengan shifting, tanpa resize otomatis.
    """

    def __init__(
        self,
        capacity: int,
        element_type: Type = object,
        iterable: Optional[Iterable[Any]] = None,
    ):
        if capacity <= 0:
            raise ValueError("capacity harus lebih dari 0")
        self._capacity = capacity
        self._size = 0
        self._element_type = element_type
        self._array = self._make_array(capacity)

        if iterable is not None:
            for value in iterable:
                self.push_back(value)

    def _make_array(self, c: int):
        return (c * ctypes.py_object)()

    def _validate_type(self, value: Any):
        if self._element_type is object:
            return
        if not isinstance(value, self._element_type):
            raise TypeError(
                f"tipe elemen harus {self._element_type.__name__}, dapat {type(value).__name__}"
            )

    def _check_index_access(self, index: int):
        if not isinstance(index, int):
            raise TypeError("index harus int")
        if index < 0 or index >= self._size:
            raise IndexError("index di luar logical size")

    def _check_index_insert(self, index: int):
        if not isinstance(index, int):
            raise TypeError("index harus int")
        if index < 0 or index > self._size:
            raise IndexError("index insert di luar range")

    def get_size(self) -> int:
        return self._size

    def get_capacity(self) -> int:
        return self._capacity

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def is_full(self) -> bool:
        return self._size == self._capacity

    def at(self, index: int):
        self._check_index_access(index)
        return self._array[index]

    def __getitem__(self, index: int):
        if isinstance(index, slice):
            raise TypeError("StaticArray tidak mendukung slicing (mirip C++ array).")
        return self.at(index)

    def __setitem__(self, index: int, value):
        if isinstance(index, slice):
            raise TypeError("StaticArray tidak mendukung slicing.")
        self._check_index_access(index)
        self._validate_type(value)
        self._array[index] = value

    def push_back(self, value):
        if self.is_full():
            raise OverflowError("StaticArray penuh: tidak bisa menambah elemen baru.")
        self._validate_type(value)
        self._array[self._size] = value
        self._size += 1

    def pop_back(self):
        if self.is_empty():
            raise IndexError("pop_back pada array kosong")
        removed = self._array[self._size - 1]
        self._array[self._size - 1] = None
        self._size -= 1
        return removed

    def insert_at(self, index: int, value):
        if self.is_full():
            raise OverflowError("StaticArray penuh: tidak bisa insert.")
        self._check_index_insert(index)
        self._validate_type(value)

        for i in range(self._size, index, -1):
            self._array[i] = self._array[i - 1]

        self._array[index] = value
        self._size += 1

    def delete_at(self, index: int):
        self._check_index_access(index)
        removed = self._array[index]

        for i in range(index, self._size - 1):
            self._array[i] = self._array[i + 1]

        self._array[self._size - 1] = None
        self._size -= 1
        return removed

    def search(self, key: Any) -> int:
        for i in range(self._size):
            if self._array[i] == key:
                return i
        return -1

    def __str__(self):
        data = ", ".join(repr(self._array[i]) for i in range(self._size))
        return f"[{data}]"

    def print_array_details(self):
        print(f"Elements of array: {self}")
        print(f"No of elements in array: {self._size}, Capacity of array: {self._capacity}")


if __name__ == "__main__":
    groceries = StaticArray(5, str, ["Apples", "Bananas", "Cucumbers"])
    groceries.push_back("Dates")
    groceries.insert_at(2, "Blueberries")
    groceries.print_array_details()
    print("Index of Dates:", groceries.search("Dates"))
    groceries.delete_at(1)
    groceries.print_array_details()
