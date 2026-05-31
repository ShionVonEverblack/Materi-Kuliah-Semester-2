def main():
    groceries = ["Apples", "Bananas", "Cucumbers", "Dates", "Elderberries", ""]
    size = len(groceries)

    for i in range(size):
        print(groceries[i], end=" ")
    print()

    print(hex(id(groceries)))
    print(hex(id(groceries[0])))
    print(hex(id(groceries[size-1])))

    groceries[5] = "Figs"

    for i in range(size):
        print(groceries[i] + " located in " + hex(id(groceries[i])))
    print()

if __name__ == "__main__":
    main()