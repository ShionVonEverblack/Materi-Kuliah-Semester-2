"""
model.py

Model classes for the Emergency Room Scheduler case study.

Design choice:
- The case study states that patients are effectively divided into separate groups
  (critical, serious, fair) and still need FIFO behavior inside each group.
- Therefore, ERModel is implemented as a specialized priority queue that uses
  three internal linked queues.

Complexity:
- schedule(patient): O(1)
- treatNext(): O(1)
- isEmpty(): O(1)
- __len__(): O(1)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


class Condition:
    """Represents a patient's condition.

    Rank meaning:
    1 -> critical (highest priority)
    2 -> serious
    3 -> fair (lowest priority)
    """

    LABELS = {1: "critical", 2: "serious", 3: "fair"}

    def __init__(self, rank: int):
        if rank not in self.LABELS:
            raise ValueError("Condition rank must be 1, 2, or 3.")
        self.rank = rank

    def __ge__(self, other: "Condition") -> bool:
        """Used for comparisons in the original case study style."""
        return self.rank >= other.rank

    def __lt__(self, other: "Condition") -> bool:
        return self.rank < other.rank

    def __str__(self) -> str:
        return self.LABELS[self.rank]

    def __repr__(self) -> str:
        return f"Condition({self.rank})"


class Patient:
    """Represents a patient with a name and condition."""

    def __init__(self, name: str, condition: Condition):
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Patient name cannot be empty.")
        self.name = cleaned_name
        self.condition = condition

    def __ge__(self, other: "Patient") -> bool:
        """Used for comparisons in the original case study style."""
        return self.condition >= other.condition

    def __str__(self) -> str:
        return f"{self.name} / {self.condition}"

    def __repr__(self) -> str:
        return f"Patient(name={self.name!r}, condition={self.condition!r})"


@dataclass
class _Node:
    value: Any
    next: Optional["_Node"] = None


class LinkedQueue:
    """Simple FIFO queue using a singly linked list."""

    def __init__(self) -> None:
        self._front: Optional[_Node] = None
        self._rear: Optional[_Node] = None
        self._size = 0

    def isEmpty(self) -> bool:
        return self._size == 0

    def enqueue(self, item: Any) -> None:
        new_node = _Node(item)
        if self.isEmpty():
            self._front = self._rear = new_node
        else:
            assert self._rear is not None
            self._rear.next = new_node
            self._rear = new_node
        self._size += 1

    def dequeue(self) -> Any:
        if self.isEmpty():
            raise IndexError("Queue is empty.")
        assert self._front is not None
        item = self._front.value
        self._front = self._front.next
        if self._front is None:
            self._rear = None
        self._size -= 1
        return item

    def peek(self) -> Any:
        if self.isEmpty():
            raise IndexError("Queue is empty.")
        assert self._front is not None
        return self._front.value

    def clear(self) -> None:
        self._front = None
        self._rear = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self):
        current = self._front
        while current is not None:
            yield current.value
            current = current.next

    def __str__(self) -> str:
        return " <- ".join(str(item) for item in self)


class ERModel:
    """Emergency room scheduler model.

    Internally this behaves like a priority queue with three priority bands, while
    preserving FIFO order inside each band.
    """

    def __init__(self) -> None:
        self._critical = LinkedQueue()
        self._serious = LinkedQueue()
        self._fair = LinkedQueue()
        self._size = 0

    def isEmpty(self) -> bool:
        return self._size == 0

    def __len__(self) -> int:
        return self._size

    def schedule(self, patient: Patient) -> None:
        if patient.condition.rank == 1:
            self._critical.enqueue(patient)
        elif patient.condition.rank == 2:
            self._serious.enqueue(patient)
        else:
            self._fair.enqueue(patient)
        self._size += 1

    def _next_queue(self) -> LinkedQueue:
        if not self._critical.isEmpty():
            return self._critical
        if not self._serious.isEmpty():
            return self._serious
        if not self._fair.isEmpty():
            return self._fair
        raise IndexError("No patients available to treat.")

    def treatNext(self) -> Patient:
        queue = self._next_queue()
        self._size -= 1
        return queue.dequeue()

    def peek(self) -> Patient:
        return self._next_queue().peek()

    def treatAll(self) -> list[Patient]:
        treated: list[Patient] = []
        while not self.isEmpty():
            treated.append(self.treatNext())
        return treated

    def __str__(self) -> str:
        parts = []
        if not self._critical.isEmpty():
            parts.append("Critical: " + ", ".join(str(p) for p in self._critical))
        if not self._serious.isEmpty():
            parts.append("Serious: " + ", ".join(str(p) for p in self._serious))
        if not self._fair.isEmpty():
            parts.append("Fair: " + ", ".join(str(p) for p in self._fair))
        return "\n".join(parts) if parts else "No waiting patients."
