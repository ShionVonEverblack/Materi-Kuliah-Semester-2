def main():

    groceries = ["Apples", "Bananas", "Cucumbers", "Dates", ""]
    
    size = 5 


    for i in range(size):
        print(groceries[i], end=" ")
    print()


    groceries[4] = "Elderberries"

    for i in range(size):
        print(groceries[i], end=" ")
    print()



    for i in range(size):
        print(groceries[i], end=" ")
    print()

if __name__ == "__main__":
    main()