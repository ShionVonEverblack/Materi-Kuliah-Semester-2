# --- BAGIAN MAIN (Sesuai Gambar C++) ---
def main():
    # Buat object DynamicArray (di C++: DynamicArray da;)
    da = DynamicArray()

    # 1. Masukkan angka 1 sampai 11
    da.push_back(1)
    da.push_back(2)
    da.push_back(3)
    da.push_back(4)
    da.push_back(5)
    da.push_back(6)
    da.push_back(7)
    da.push_back(8)
    da.push_back(9)
    da.push_back(10)
    da.push_back(11)

    # Tampilkan detail awal
    da.print_array_details()

    # 2. Shrink Array (Kecilkan kapasitas sesuai jumlah isi)
    da.shrink_array()
    print(f"Capacity of array after shrinking : {da.capacity}")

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