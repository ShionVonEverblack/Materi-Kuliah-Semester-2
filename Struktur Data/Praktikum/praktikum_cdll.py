"""
Praktikum Struktur Data – Pertemuan: Double dan Circular Linked List
Implementasi Caesar Cipher menggunakan Circular Doubly Linked List (CDLL)
Sistem Komunikasi Militer – Rotating Disk Cipher
"""


# ============================================================
# 1. Struktur Node Doubly Linked List
# ============================================================
class Node:
    """Node untuk doubly linked list dengan pointer next dan prev."""

    def __init__(self, value: str) -> None:
        self.value: str = value
        self.next: "Node | None" = None
        self.prev: "Node | None" = None

    def __repr__(self) -> str:
        return f"Node({self.value!r})"


# ============================================================
# 2. Class CircularDoublyLinkedList
# ============================================================
class CircularDoublyLinkedList:
    """
    Circular Doubly Linked List (CDLL).

    Kondisi circular yang dijaga:
      - tail.next  == head
      - head.prev  == tail
    """

    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None
        self.size: int = 0

    # ---------- operasi dasar ----------

    def append(self, value: str) -> None:
        """Tambah node di akhir list, jaga kondisi circular."""
        new_node = Node(value)

        if self.head is None:
            # list kosong → node tunggal, circular ke diri sendiri
            self.head = new_node
            self.tail = new_node
            new_node.next = new_node
            new_node.prev = new_node
        else:
            # sisipkan sebelum head (= setelah tail)
            assert self.tail is not None
            new_node.prev = self.tail
            new_node.next = self.head
            self.tail.next = new_node
            self.head.prev = new_node
            self.tail = new_node

        self.size += 1

    def find(self, value: str) -> "Node | None":
        """Cari node berdasarkan value. Mengembalikan None jika tidak ada."""
        if self.head is None:
            return None

        current = self.head
        while True:
            if current.value == value:
                return current
            current = current.next
            assert current is not None
            if current is self.head:
                break
        return None

    def display(self) -> str:
        """Tampilkan seluruh isi CDLL dalam bentuk string."""
        if self.head is None:
            return "(kosong)"

        parts: list[str] = []
        current = self.head
        while True:
            assert current is not None
            parts.append(current.value)
            current = current.next
            assert current is not None
            if current is self.head:
                break

        return " ↔ ".join(parts) + " ↔ (kembali ke " + self.head.value + ")"

    def is_circular(self) -> bool:
        """Verifikasi apakah kondisi circular terpenuhi."""
        if self.head is None or self.tail is None:
            return self.head is None and self.tail is None
        return self.tail.next is self.head and self.head.prev is self.tail


# ============================================================
# 3. Membangun Rotating Disk Alphabet (A → B → … → Z → A)
# ============================================================
def build_alphabet_disk() -> CircularDoublyLinkedList:
    """
    Bangun CDLL berisi 26 huruf kapital A-Z.
    Hasilnya adalah "rotating disk" yang circular:
      A → B → C → ... → Z → kembali ke A
    """
    disk = CircularDoublyLinkedList()
    for code in range(ord("A"), ord("Z") + 1):
        disk.append(chr(code))
    return disk


# ============================================================
# 4. Class MilitaryCircularCipher
# ============================================================
class MilitaryCircularCipher:
    """
    Implementasi caesar cipher tanpa modul eksternal menggunakan CDLL.

    Aturan:
      - shift > 0 → traversal maju menggunakan next
      - shift < 0 → traversal mundur menggunakan prev
      - Tidak mengonversi ke array untuk diproses
      - Tidak membangun ulang linked list saat shift berubah
      - Karakter non-alfabet tidak diubah dan tidak dimasukkan ke disk
      - Tidak menggunakan operasi modulo eksplisit
    """

    def __init__(self) -> None:
        # Disk dibangun SEKALI, tidak dibangun ulang
        self._disk: CircularDoublyLinkedList = build_alphabet_disk()

    def _traverse(self, start_node: Node, shift: int) -> Node:
        """
        Traverse dari start_node sebanyak |shift| langkah.
        shift > 0 → maju (next), shift < 0 → mundur (prev).

        Karena CDLL bersifat circular, wrap-around terjadi secara alami
        tanpa operasi modulo eksplisit.
        """
        current = start_node

        if shift > 0:
            for _ in range(shift):
                assert current.next is not None
                current = current.next
        elif shift < 0:
            for _ in range(-shift):
                assert current.prev is not None
                current = current.prev

        return current

    def encrypt(self, message: str, shift: int) -> str:
        """
        Enkripsi pesan (shift positif = maju, negatif = mundur).
        Karakter non-alfabet tidak diubah.
        """
        result_chars: list[str] = []

        for char in message:
            if char.isalpha():
                # Tentukan apakah huruf kecil atau kapital
                is_lower = char.islower()
                upper_char = char.upper()

                # Cari node di disk (disk berisi huruf kapital)
                node = self._disk.find(upper_char)
                assert node is not None, f"Huruf '{upper_char}' tidak ditemukan di disk"

                # Traverse sebanyak shift langkah
                shifted_node = self._traverse(node, shift)

                # Kembalikan ke case semula
                result_char = shifted_node.value.lower() if is_lower else shifted_node.value
                result_chars.append(result_char)
            else:
                # Non-alfabet tidak diubah
                result_chars.append(char)

        return "".join(result_chars)

    def decrypt(self, message: str, shift: int) -> str:
        """
        Dekripsi pesan = enkripsi dengan arah shift dibalik.
        """
        return self.encrypt(message, -shift)


# ============================================================
# 5. Program Utama (Interaktif)
# ============================================================
def ask_integer(prompt: str) -> int:
    """Minta input integer dari user, ulangi jika gagal."""
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("  ⚠ Input harus berupa bilangan bulat. Coba lagi.")


def print_separator(title: str = "") -> None:
    line = "=" * 60
    print(f"\n{line}")
    if title:
        print(f"  {title}")
        print(line)


def main() -> None:
    cipher = MilitaryCircularCipher()

    print_separator("SISTEM KOMUNIKASI MILITER")
    print("  Caesar Cipher – Circular Doubly Linked List")
    print("=" * 60)

    # --- Tampilkan struktur disk ---
    print_separator("1. Struktur Rotating Disk Alphabet")
    disk = cipher._disk
    print(f"  Jumlah node : {disk.size}")
    print(f"  Isi disk    : {disk.display()}")
    print(f"  Circular?   : {disk.is_circular()}")
    assert disk.head is not None and disk.tail is not None
    print(f"  tail.next   : {disk.tail.next!r}  (== head? {disk.tail.next is disk.head})")
    print(f"  head.prev   : {disk.head.prev!r}  (== tail? {disk.head.prev is disk.tail})")

    # --- Enkripsi & Dekripsi ---
    print_separator("2. Enkripsi & Dekripsi Pesan")
    plaintext = input("  Masukkan pesan: ")
    shift = ask_integer("  Masukkan nilai shift: ")

    encrypted = cipher.encrypt(plaintext, shift)
    decrypted = cipher.decrypt(encrypted, shift)

    print(f"\n  Plaintext   : {plaintext}")
    print(f"  Shift       : {shift}")
    print(f"  Encrypted   : {encrypted}")
    print(f"  Decrypted   : {decrypted}")
    print(f"  Cocok?      : {decrypted == plaintext}")

    # --- Demo: Ubah shift tanpa rebuild disk ---
    print_separator("3. Demo: Ubah Shift Tanpa Rebuild Disk")
    new_shift = ask_integer("  Masukkan shift baru: ")

    encrypted2 = cipher.encrypt(plaintext, new_shift)
    decrypted2 = cipher.decrypt(encrypted2, new_shift)

    print(f"\n  Plaintext   : {plaintext}")
    print(f"  Shift baru  : {new_shift}")
    print(f"  Encrypted   : {encrypted2}")
    print(f"  Decrypted   : {decrypted2}")
    print(f"  Cocok?      : {decrypted2 == plaintext}")
    print("  (Disk TIDAK dibangun ulang – struktur sama)")

    # --- Demo: Shift negatif ---
    print_separator("4. Demo: Shift Negatif (Traversal Mundur)")
    neg_shift = -shift if shift > 0 else shift - 3

    encrypted3 = cipher.encrypt(plaintext, neg_shift)
    decrypted3 = cipher.decrypt(encrypted3, neg_shift)

    print(f"\n  Plaintext   : {plaintext}")
    print(f"  Shift       : {neg_shift}")
    print(f"  Encrypted   : {encrypted3}")
    print(f"  Decrypted   : {decrypted3}")
    print(f"  Cocok?      : {decrypted3 == plaintext}")

    # --- Contoh: Pesan militer ---
    print_separator("5. Contoh Pesan Militer")
    military_msg = "Serangan dimulai pukul tujuh pagi. Posisi Alpha siap."
    mil_shift = 19
    mil_enc = cipher.encrypt(military_msg, mil_shift)
    mil_dec = cipher.decrypt(mil_enc, mil_shift)

    print(f"  Pesan asli  : {military_msg}")
    print(f"  Shift       : {mil_shift}")
    print(f"  Terenkripsi : {mil_enc}")
    print(f"  Terdekripsi : {mil_dec}")
    print(f"  Cocok?      : {mil_dec == military_msg}")

    # --- Verifikasi ciphertext dari praktikum sebelumnya ---
    print_separator("6. Verifikasi Ciphertext Soal Sebelumnya")
    old_cipher = "azhj sdqcdmfzq rhz-rhz, azfh ldqdjz xzmf sdqkzlazs ozgzl. izgzs sdqzrz ahzrz rziz, azfh ldqdjz xzmf sdqahzrz."
    print(f"  Ciphertext  : {old_cipher}")
    # Brute force tanpa modul
    print("\n  Mencoba semua shift (0-25):")
    for s in range(26):
        result = cipher.decrypt(old_cipher, s)
        marker = " << TERBAIK" if s == 25 else ""
        print(f"    Shift {s:2d}: {result}{marker}")

    best_dec = cipher.decrypt(old_cipher, 25)
    print(f"\n  Hasil terbaik (shift=25): {best_dec}")

    print_separator("SELESAI")


if __name__ == "__main__":
    main()
