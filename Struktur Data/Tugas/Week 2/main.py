from dynamic import DynamicArray
from static import StaticArray


def demo_static_array():
    print("=== StaticArray Demo ===")
    arr = StaticArray(5, str, ["Apples", "Bananas", "Cucumbers"])
    arr.push_back("Dates")
    arr.insert_at(2, "Blueberries")
    arr.print_array_details()
    print("Search 'Dates':", arr.search("Dates"))
    print("Delete index 1:", arr.delete_at(1))
    arr.print_array_details()
    print()


def demo_dynamic_array():
    print("=== DynamicArray Demo ===")
    arr = DynamicArray(element_type=int)
    for value in range(1, 12):
        arr.push_back(value)

    arr.print_array_details()
    arr.insert_at(3, 50)
    print("After insert_at(3, 50):")
    arr.print_array_details()
    print("Delete index 3:", arr.delete_at(3))
    print("Pop back:", arr.pop_back())
    print("Search 5:", arr.search(5))
    arr.print_array_details()
    print()


if __name__ == "__main__":
    demo_static_array()
    demo_dynamic_array()
