class Node:
    def __init__(self, value=None):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def __iter__(self):
        current = self.head
        while current:
            yield current
            current = current.next


class StackLinkedList:

    def __init__(self):
        self.linked_list = LinkedList()

    def is_empty(self):
        return self.linked_list.head is None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.linked_list.head
        self.linked_list.head = new_node
        self.linked_list.size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")

        top_value = self.linked_list.head.value
        self.linked_list.head = self.linked_list.head.next
        self.linked_list.size -= 1
        return top_value

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.linked_list.head.value

    def __len__(self):
        return self.linked_list.size

    def __str__(self):
        values = [str(node.value) for node in self.linked_list]
        return " -> ".join(values) if values else "(empty)"


class PalindromeChecker:
    @staticmethod
    def _normalize(text, case_sensitive=False, keep_non_alnum=False):
        normalized = text if case_sensitive else text.lower()
        if keep_non_alnum:
            return normalized
        return "".join(ch for ch in normalized if ch.isalnum())

    @staticmethod
    def is_palindrome(text, case_sensitive=False, keep_non_alnum=False):
        processed = PalindromeChecker._normalize(
            text,
            case_sensitive=case_sensitive,
            keep_non_alnum=keep_non_alnum,
        )

        stack = StackLinkedList()

        for char in processed:
            stack.push(char)

        for char in processed:
            if char != stack.pop():
                return False, processed

        return True, processed


def main():
    print("=== Palindrome Checker (Stack + Linked List) ===")
    print("Ketik teks, lalu program cek apakah palindrome.")
    print("Tekan Enter tanpa isi untuk keluar.\n")

    while True:
        user_input = input("Input string: ").strip()

        if user_input == "":
            print("Program selesai.")
            break

        result, processed = PalindromeChecker.is_palindrome(user_input)

        print(f"Processed: {processed}")
        if result:
            print(f"'{user_input}' adalah PALINDROME.\n")
        else:
            print(f"'{user_input}' BUKAN palindrome.\n")


if __name__ == "__main__":
    main()
