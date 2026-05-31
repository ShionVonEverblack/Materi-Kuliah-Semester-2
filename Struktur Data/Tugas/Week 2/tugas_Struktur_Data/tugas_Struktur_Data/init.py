class DynamicArray:
    def __init__(self, capacity=1):
        self.capacity = capacity
        self.size = 0
        self.array = [0] * capacity

    def get_size(self):
        return self.size

    def get_capacity(self):
        return self.capacity

def main():
    my_array = DynamicArray()
    print(my_array.get_capacity())
    print(my_array.get_size())

if __name__ == "__main__":
    main()