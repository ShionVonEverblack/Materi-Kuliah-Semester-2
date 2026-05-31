class DynamicArray:
    def __init__(self, capacity=4):
        self.capacity = capacity
        self.size = 0
        self.array = [0] * capacity

    # --- 1. INSERT BELAKANG (push_back) ---
    def push_back(self, value):
        if self.size == self.capacity:
            self.grow_array() 
        self.array[self.size] = value
        self.size += 1

    # --- 2. INSERT TENGAH (insert_at) ---
    def insert_at(self, index, value):
        if index < 0 or index > self.size:
            print(f" [x] Error: Index {index} tidak valid")
            return

        if self.size == self.capacity:
            self.grow_array()
            
        # Geser elemen dari belakang ke depan
        for i in range(self.size - 1, index - 1, -1):
            self.array[i + 1] = self.array[i]
            
        self.array[index] = value
        self.size += 1
        print(f" >> InsertAt index {index}: {value}")

    # --- 3. DELETE BELAKANG (pop_back) ---
    def pop_back(self):
        if self.size > 0:
            self.array[self.size - 1] = 0
            self.size -= 1
            
            # Cek shrink otomatis (jika isi tinggal setengah kapasitas)
            if self.size > 0 and self.size == (self.capacity // 2):
                self.shrink_array()
        else:
            print("Array kosong!")

    # --- 4. DELETE TENGAH (delete_at) ---
    def delete_at(self, index):
        if index < 0 or index >= self.size:
            print(f" [x] Error: Index {index} tidak valid untuk dihapus")
            return

        print(f" >> DeleteAt index {index}: Menghapus angka {self.array[index]}")

        # Geser elemen ke kiri
        for i in range(index, self.size - 1):
            self.array[i] = self.array[i + 1]

        self.array[self.size - 1] = 0
        self.size -= 1

        # Cek Shrink otomatis
        if self.size > 0 and self.size == (self.capacity // 2):
            self.shrink_array()

    # --- 5. SEARCH (Mencari Data) ---
    def search(self, key):
        for i in range(self.size):
            if self.array[i] == key:
                return i 
        return -1 

    # --- 6. GROW (Membesar) ---
    def grow_array(self):
        print(f"   [!] Array Penuh! Grow: {self.capacity} -> {self.capacity * 2}")
        new_capacity = self.capacity * 2
        temp = [0] * new_capacity
        for i in range(self.size):
            temp[i] = self.array[i]
        self.array = temp
        self.capacity = new_capacity

    # --- 7. SHRINK (Mengecil) ---
    def shrink_array(self):
        print(f"   [!] Array Lega! Shrink: {self.capacity} -> {self.size}")
        self.capacity = self.size
        temp = [0] * self.capacity
        for i in range(self.size):
            temp[i] = self.array[i]
        self.array = temp

    # --- 8. PRINT DETAILS ---
    def print_array_details(self):
        print("Elements of array : ", end="")
        for i in range(self.size):
            print(self.array[i], end=" ")
        print() 
        print(f"No of elements in array : {self.size}, Capacity of array : {self.capacity}")
        print("-" * 40)

    # --- 9. IS EMPTY ---
    def is_empty(self):
        return self.size == 0

# --- MAIN SESUAI TUGAS BARU ---
def main():
    da = DynamicArray()

    # 1. Masukkan angka 1 sampai 11
    for i in range(1, 12):
        da.push_back(i)
    
    # Tampilkan detail awal
    da.print_array_details()

    # 2. Shrink Array manual
    da.shrink_array()
    print(f"Capacity of array after shrinking : {da.capacity}")
    print("-" * 40)

    # 3. Insert angka 50 di index 3
    print("\nAfter inserting at index 3 ")
    da.insert_at(3, 50)
    da.print_array_details()

    # 4. Hapus elemen terakhir (Pop Back)
    print("\nAfter delete last element ")
    da.pop_back()
    da.print_array_details()

    # 5. Hapus elemen di index 3 (Delete At)
    print("\nAfter deleting at index 3 ")
    da.delete_at(3)
    da.print_array_details()

    # 6. Cari angka 5 (Search)
    print("\nSearching 5 in array ")
    index = da.search(5)
    
    if index != -1:
        print(f"Element found at index : {index}")
    else:
        print("Element not found ")

if __name__ == "__main__":
    main()