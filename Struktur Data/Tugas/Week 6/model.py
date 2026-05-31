class Condition:
    """Mewakili tingkat kondisi pasien di ruang gawat darurat."""

    LABELS = {
        1: "critical",
        2: "serious",
        3: "fair",
    }

    def __init__(self, rank):
        if rank not in self.LABELS:
            raise ValueError("Condition rank must be 1, 2, or 3.")
        self.rank = rank

    def __ge__(self, other):
        """Digunakan jika objek condition perlu dibandingkan langsung."""
        return self.rank >= other.rank

    def __str__(self):
        return self.LABELS[self.rank]


class Patient:
    """Menyimpan nama pasien dan tingkat kondisinya."""

    def __init__(self, name, condition):
        if not isinstance(condition, Condition):
            raise TypeError("condition must be a Condition object.")

        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Patient name cannot be empty.")

        self.name = cleaned_name
        self.condition = condition

    def __ge__(self, other):
        """Digunakan jika objek patient perlu dibandingkan langsung."""
        return self.condition >= other.condition

    def __str__(self):
        return f"{self.name} / {self.condition}"


class Node:
    """Simpul pada linked priority queue."""

    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node


class LinkedPriorityQueue:
    """
    Priority queue berbasis singly linked list.

    Rank kecil berarti prioritas lebih tinggi:
    1 = critical, 2 = serious, 3 = fair.
    Jika prioritas sama, antrean tetap FIFO.
    """

    def __init__(self):
        self.front = None
        self.size = 0

    def is_empty(self):
        return self.front is None

    def enqueue(self, item):
        new_node = Node(item)

        if self.is_empty():
            self.front = new_node
            self.size += 1
            return

        if item.condition.rank < self.front.value.condition.rank:
            new_node.next = self.front
            self.front = new_node
            self.size += 1
            return

        current = self.front
        while (
            current.next is not None
            and current.next.value.condition.rank <= item.condition.rank
        ):
            current = current.next

        new_node.next = current.next
        current.next = new_node
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Priority queue is empty.")

        removed_item = self.front.value
        self.front = self.front.next
        self.size -= 1
        return removed_item

    def peek(self):
        if self.is_empty():
            raise IndexError("Priority queue is empty.")
        return self.front.value

    def __len__(self):
        return self.size

    def __iter__(self):
        current = self.front
        while current is not None:
            yield current.value
            current = current.next

    def __str__(self):
        return "\n".join(str(patient) for patient in self) or "(empty)"


class ERModel:
    """Model aplikasi emergency room scheduler."""

    def __init__(self):
        self.patients = LinkedPriorityQueue()

    def isEmpty(self):
        return self.patients.is_empty()

    def schedule(self, patient):
        self.patients.enqueue(patient)

    def treatNext(self):
        return self.patients.dequeue()

    def __len__(self):
        return len(self.patients)

    def __str__(self):
        return str(self.patients)
