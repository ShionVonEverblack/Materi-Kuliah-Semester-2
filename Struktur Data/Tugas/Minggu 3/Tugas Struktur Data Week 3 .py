class Node:
    def __init__(self, nim, nilai):
        self.nim = nim
        self.nilai = nilai
        self.next = None


class LinkedListNilai:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_end(self, nim, nilai):
        new_node = Node(nim, nilai)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        self.tail.next = new_node
        self.tail = new_node

    def print_list(self, judul="Daftar nilai mahasiswa"):
        print(judul)
        temp = self.head
        no = 1
        while temp:
            print(f"{no}. NIM: {temp.nim}, Nilai: {temp.nilai}")
            temp = temp.next
            no += 1

    def sort_desc(self):
        if self.head is None or self.head.next is None:
            return

        swapped = True
        while swapped:
            swapped = False
            curr = self.head
            while curr.next:
                if curr.nilai < curr.next.nilai:
                    curr.nim, curr.next.nim = curr.next.nim, curr.nim
                    curr.nilai, curr.next.nilai = curr.next.nilai, curr.nilai
                    swapped = True
                curr = curr.next

    def average_nilai(self):
        if self.head is None:
            return 0.0

        total = 0
        count = 0
        temp = self.head
        while temp:
            total += temp.nilai
            count += 1
            temp = temp.next
        return total / count

    def highest_after_sorted(self):
        return self.head


if __name__ == "__main__":
    llist = LinkedListNilai()

    data_mahasiswa = [
        ("25032014001", 78),
        ("25032014002", 90),
        ("25032014003", 85),
        ("25032014004", 67),
        ("25032014005", 95),
        ("25032014006", 88),
        ("25032014007", 72),
        ("25032014008", 91),
        ("25032014009", 80),
        ("25032014010", 76),
    ]

    for nim, nilai in data_mahasiswa:
        llist.add_end(nim, nilai)

    llist.print_list("Sebelum diurutkan:")

    llist.sort_desc()
    print()
    llist.print_list("Setelah diurutkan (nilai tertinggi -> terendah):")

    rata_rata = llist.average_nilai()
    print(f"\nRata-rata nilai: {rata_rata:.2f}")

    tertinggi = llist.highest_after_sorted()
    if tertinggi:
        print(
            f"Mahasiswa dengan nilai tertinggi: "
            f"NIM {tertinggi.nim}, Nilai {tertinggi.nilai}"
        )

    print("\nKompleksitas waktu:")
    print("- Menambahkan data di akhir (add_end): O(1) per data, O(n) untuk n data")
    print("- Mengurutkan nilai (bubble sort): O(n^2)")
    print("- Menampilkan nilai tertinggi setelah sorting: O(1)")


#Kompleksitas Waktu (Big-O)
#1. Menambahkan data (append)
#- Jika punya tail pointer (seperti program di atas): O(1) per penambahan.
#- Jika tanpa tail dan harus mencari node terakhir dulu: O(n) per penambahan. 
#2. Mengurutkan nilai tertinggi → terendah
#- Program di atas memakai Merge Sort untuk linked list: O(n log n).
#3. Menampilkan mahasiswa dengan nilai tertinggi
#- Jika sudah di-sort DESC: ambil head ⇒ O(1).
#- Jika belum di-sort dan harus mencari maksimum dengan traversal ⇒ O(n). 