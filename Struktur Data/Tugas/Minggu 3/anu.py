class Node:
    def __init__(self, nim, nilai):
        self.nim = nim
        self.nilai = nilai
        self.next = None


class LinkedListNilai:
    def __init__(self):
        self.head = None

    def add_end(self, nim, nilai):
        new_node = Node(nim, nilai)

        if self.head is None:
            self.head = new_node
            return

        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def print_list(self):
        temp = self.head
        no = 1
        print("Daftar nilai mahasiswa:")
        while temp:
            print(f"{no}. NIM: {temp.nim}, Nilai: {temp.nilai}")
            temp = temp.next
            no += 1

    def sort_desc(self):
        if self.head is None or self.head.next is None:
            return

        # Bubble sort dengan menukar isi data node (nim, nilai)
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
        # Setelah sort descending, nilai tertinggi ada di head.
        return self.head


if __name__ == "__main__":
    llist = LinkedListNilai()

    data_mahasiswa = [
        ("231001", 78),
        ("231002", 90),
        ("231003", 85),
        ("231004", 67),
        ("231005", 95),
        ("231006", 88),
        ("231007", 72),
        ("231008", 91),
        ("231009", 80),
        ("231010", 76),
    ]

    for nim, nilai in data_mahasiswa:
        llist.add_end(nim, nilai)

    print("Sebelum diurutkan:")
    llist.print_list()

    llist.sort_desc()
    print("\nSetelah diurutkan (nilai tertinggi -> terendah):")
    llist.print_list()

    rata_rata = llist.average_nilai()
    print(f"\nRata-rata nilai: {rata_rata:.2f}")

    tertinggi = llist.highest_after_sorted()
    if tertinggi:
        print(f"Mahasiswa dengan nilai tertinggi: NIM {tertinggi.nim}, Nilai {tertinggi.nilai}")

    print("\nKompleksitas waktu:")
    print("- Menambahkan data di akhir (add_end): O(n) per data, O(n^2) untuk n data")
    print("- Mengurutkan nilai (bubble sort): O(n^2)")
    print("- Menampilkan nilai tertinggi setelah sorting: O(1)")
