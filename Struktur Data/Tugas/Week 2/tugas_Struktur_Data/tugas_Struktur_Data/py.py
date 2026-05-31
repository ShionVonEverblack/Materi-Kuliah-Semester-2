class DynamicArray:
    def __init__(self, capacity=1): # Default capacity 1
        self.capacity = capacity
        self.size = 0
        self.array = [0] * capacity # Membuat array kosong

    # --- Fungsi yang baru Anda buat ---
    def push_back(self, value):
        # Cek apakah penuh
        if self.size == self.capacity:
            self.grow_array() 

        # Masukkan data
        self.array[self.size] = value
        self.size += 1
        print(f"Berhasil memasukkan angka: {value}")

    # --- Placeholder (Wadah Kosong) untuk grow_array ---
    # Fungsi ini diperlukan karena dipanggil di dalam push_back
    def grow_array(self):
        print(" [!] Array penuh! (Logika grow_array belum dibuat)")
        # Di slide selanjutnya, kita akan isi logika untuk memperbesar array di sini.
        pass 

    def get_size(self):
        return self.size

    def print_array(self):
        # Fungsi bantuan untuk melihat isi array
        print("Isi Array saat ini:", end=" ")
        for i in range(self.size):
            print(self.array[i], end=" ")
        print()

# --- Bagian Utama (Main) untuk Menjalankan Kode ---
def main():
    # 1. Buat array dengan kapasitas awal 5
    my_array = DynamicArray(5)
    
    # 2. Coba masukkan data (push_back)
    my_array.push_back(10)
    my_array.push_back(20)
    my_array.push_back(30)

    # 3. Lihat hasilnya
    my_array.print_array()
    print("Ukuran (size) saat ini: " + str(my_array.get_size()))

if __name__ == "__main__":
    main()