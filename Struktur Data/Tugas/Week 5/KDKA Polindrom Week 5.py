# Class Node dipakai untuk membuat satu simpul pada linked list
class Node:
    # Constructor untuk mengisi nilai node dan pointer ke node berikutnya
    def __init__(self, value, next_node=None):
        # Menyimpan data yang ada di node
        self.value = value
        # Menyimpan referensi ke node selanjutnya
        self.next = next_node


# Class LinkedListStack adalah implementasi stack menggunakan linked list
class LinkedListStack:
    # Constructor untuk menyiapkan stack kosong
    def __init__(self):
        # Top menunjuk ke elemen paling atas stack
        self.top = None
        # Size menyimpan jumlah elemen di dalam stack
        self.size = 0

    # Mengecek apakah stack masih kosong
    def is_empty(self):
        # Jika top bernilai None, berarti stack kosong
        return self.top is None

    # Menambahkan elemen baru ke bagian atas stack
    def push(self, value):
        # Membuat node baru dan menjadikannya top baru
        self.top = Node(value, self.top)
        # Menambah jumlah elemen stack
        self.size += 1

    # Mengambil dan menghapus elemen paling atas stack
    def pop(self):
        # Jika stack kosong, munculkan error
        if self.is_empty():
            raise IndexError("Stack kosong")

        # Simpan nilai dari elemen teratas sebelum dihapus
        value = self.top.value
        # Pindahkan top ke node berikutnya
        self.top = self.top.next
        # Kurangi jumlah elemen stack
        self.size -= 1
        # Kembalikan nilai yang diambil dari stack
        return value


# Fungsi untuk mengecek apakah sebuah teks merupakan palindrome
def is_palindrome(text):
    # Membuat stack kosong
    stack = LinkedListStack()
    # Ubah semua huruf menjadi kecil agar perbandingan konsisten
    processed = text.lower()

    # Masukkan setiap karakter ke stack
    for char in processed:
        stack.push(char)

    # Bandingkan karakter asli dengan karakter hasil pop dari stack
    for char in processed:
        # Jika ada karakter yang berbeda, berarti bukan palindrome
        if char != stack.pop():
            return False

    # Jika semua karakter sama, berarti palindrome
    return True


# Fungsi utama program
def main():
    # Meminta input dari pengguna lalu menghapus spasi di awal dan akhir
    text = input("Masukkan kata yang ingin dicek: ").strip()

    # Jika input kosong, tampilkan pesan lalu hentikan program
    if not text:
        print("kosng bang, tulis sesuatu gih")
        return

    # Jika hasil pengecekan True, tampilkan bahwa teks adalah palindrome
    if is_palindrome(text):
        print(f'"{text}" ya itu palindrome')
    # Jika tidak, tampilkan bahwa teks bukan palindrome
    else:
        print(f'"{text}" itu bukan palindrome jir')


# Menjalankan fungsi main hanya jika file dieksekusi langsung
if __name__ == "__main__":
    main()
