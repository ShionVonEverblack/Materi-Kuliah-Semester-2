from dataclasses import dataclass


@dataclass
class Node:
    value: str
    next: "Node | None" = None


class SingleLinkedList:
    def __init__(self) -> None:
        self.head: Node | None = None
        self.tail: Node | None = None

    @classmethod
    def from_text(cls, text: str) -> "SingleLinkedList":
        linked_list = cls()
        for char in text:
            linked_list.append(char)
        return linked_list

    def append(self, value: str) -> None:
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        assert self.tail is not None
        self.tail.next = new_node
        self.tail = new_node

    def to_text(self) -> str:
        chars: list[str] = []
        current = self.head
        while current is not None:
            chars.append(current.value)
            current = current.next
        return "".join(chars)


class CaesarCipher:
    ALPHABET_SIZE = 26

    def _shift_char(self, char: str, shift: int) -> str:
        if "a" <= char <= "z":
            base = ord("a")
            return chr((ord(char) - base + shift) % self.ALPHABET_SIZE + base)

        if "A" <= char <= "Z":
            base = ord("A")
            return chr((ord(char) - base + shift) % self.ALPHABET_SIZE + base)

        return char

    def encrypt_array(self, text: str, shift: int) -> str:
        chars = list(text)
        for i in range(len(chars)):
            chars[i] = self._shift_char(chars[i], shift)
        return "".join(chars)

    def decrypt_array(self, text: str, shift: int) -> str:
        return self.encrypt_array(text, -shift)

    def encrypt_linked_list(self, text: str, shift: int) -> str:
        linked_list = SingleLinkedList.from_text(text)
        current = linked_list.head

        while current is not None:
            current.value = self._shift_char(current.value, shift)
            current = current.next

        return linked_list.to_text()

    def decrypt_linked_list(self, text: str, shift: int) -> str:
        return self.encrypt_linked_list(text, -shift)

    def encrypt(self, text: str, shift: int, structure: str = "array") -> str:
        structure = structure.lower()
        if structure == "array":
            return self.encrypt_array(text, shift)
        if structure == "linked_list":
            return self.encrypt_linked_list(text, shift)
        raise ValueError("Struktur tidak valid. Gunakan 'array' atau 'linked_list'.")

    def decrypt(self, text: str, shift: int, structure: str = "array") -> str:
        structure = structure.lower()
        if structure == "array":
            return self.decrypt_array(text, shift)
        if structure == "linked_list":
            return self.decrypt_linked_list(text, shift)
        raise ValueError("Struktur tidak valid. Gunakan 'array' atau 'linked_list'.")

    def _score_indonesian_text(self, text: str) -> int:
        words = [
            "yang",
            "dan",
            "di",
            "ke",
            "untuk",
            "tidak",
            "bagi",
            "mereka",
            "terbiasa",
            "terdengar",
            "saja",
        ]

        lower_text = text.lower()
        score = 0
        for word in words:
            score += lower_text.count(word) * (2 + len(word))
        score += lower_text.count(" ") * 2
        return score

    def crack_without_known_shift(
        self, text: str, structure: str = "array"
    ) -> tuple[int, str, list[tuple[int, str]]]:
        candidates: list[tuple[int, str]] = []

        for shift in range(self.ALPHABET_SIZE):
            plaintext = self.decrypt(text, shift, structure)
            candidates.append((shift, plaintext))

        best_shift, best_text = max(
            candidates, key=lambda item: self._score_indonesian_text(item[1])
        )
        return best_shift, best_text, candidates


def ask_integer(prompt: str) -> int:
    while True:
        raw_value = input(prompt).strip()
        try:
            return int(raw_value)
        except ValueError:
            print("Input harus berupa bilangan bulat. Coba lagi.")


def choose_structure() -> str:
    while True:
        print("\nPilih struktur data:")
        print("1. Array")
        print("2. Single linked-list")
        choice = input("Masukkan pilihan (1/2): ").strip()

        if choice == "1":
            return "array"
        if choice == "2":
            return "linked_list"
        print("Pilihan tidak valid. Gunakan 1 atau 2.")


def print_bruteforce_candidates(candidates: list[tuple[int, str]]) -> None:
    print("\nSemua kemungkinan dekripsi (0-25):")
    for shift, plaintext in candidates:
        print(f"Shift {shift:2d}: {plaintext}")


def main() -> None:
    cipher = CaesarCipher()

    print("=== Caesar Cipher (Array + Single Linked-List) ===")
    structure = choose_structure()

    plaintext = input("\nMasukkan pesan yang ingin dienkripsi: ")
    shift = ask_integer("Masukkan nilai shift (boleh positif/negatif): ")

    encrypted = cipher.encrypt(plaintext, shift, structure)
    decrypted = cipher.decrypt(encrypted, shift, structure)

    print("\nHasil proses:")
    print(f"Plaintext : {plaintext}")
    print(f"Shift     : {shift}")
    print(f"Encrypted : {encrypted}")
    print(f"Decrypted : {decrypted}")

    print("\n=== Dekripsi Saat Shift Tidak Diketahui ===")
    unknown_text = input(
        "Masukkan ciphertext untuk di-crack (kosongkan untuk pakai soal): "
    ).strip()

    secret_ciphertext = (
        "azhj sdqcdmfzq rhz-rhz, azfh ldqdjz xzmf sdqkzlazs ozgzl. "
        "izgzs sdqzrz ahzrz rziz, azfh ldqdjz xzmf sdqahzrz."
    )

    if not unknown_text:
        unknown_text = secret_ciphertext
        print("\nCiphertext soal digunakan otomatis.")

    best_shift, best_text, candidates = cipher.crack_without_known_shift(
        unknown_text, structure
    )
    print(f"\nKemungkinan terbaik: shift {best_shift}")
    print(f"Hasil dekripsi terbaik: {best_text}")
    print_bruteforce_candidates(candidates)

    print("\n=== Jawaban Nomor 6 (Kode Rahasia PDF) ===")
    shift_secret, text_secret, _ = cipher.crack_without_known_shift(
        secret_ciphertext, structure
    )
    print(f"Shift terbaik: {shift_secret}")
    print(f"Teks asli   : {text_secret}")


if __name__ == "__main__":
    main()
