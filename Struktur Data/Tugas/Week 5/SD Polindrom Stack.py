class StackArray:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.arr = [None] * capacity   
        self.top = -1                

    def is_empty(self) -> bool:
        return self.top == -1

    def is_full(self) -> bool:
        return self.top == self.capacity - 1

    def push(self, value: str) -> None:
        if self.is_full():
            raise OverflowError("Stack penuh")
        self.top += 1
        self.arr[self.top] = value

    def pop(self) -> str:
        if self.is_empty():
            raise IndexError("Stack kosong")
        value = self.arr[self.top]
        self.top -= 1
        return value


def is_palindrome_static_array(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    stack = StackArray(len(cleaned)) 

    for ch in cleaned:
        stack.push(ch)
    rev_chars = []
    while not stack.is_empty():
        rev_chars.append(stack.pop())

    return cleaned == "".join(rev_chars)

text = input().strip()

if is_palindrome_static_array(text):
    print("Palindrome")
else:
    print("Not Palindrome")