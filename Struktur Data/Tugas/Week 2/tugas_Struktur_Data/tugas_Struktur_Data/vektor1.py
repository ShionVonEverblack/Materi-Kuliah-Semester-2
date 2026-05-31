def main():
    
    groceries = []
    

    print(f"is vector empty? {1 if not groceries else 0}")
    
    
    groceries.append("Apples")
    groceries.append("Bananas")
    groceries.append("Cucumbers")
    groceries.append("Dates")
    groceries.append("Elderberries")
    
    print(f"is vector empty? {1 if not groceries else 0}")
    print(f"vector size: {len(groceries)}")
    
    
    print(f"First item: {groceries[0]}")
    print(f"Third item: {groceries[2]}")
    print(f"Last item: {groceries[-1]}") 
    

    groceries.insert(0, "Almonds")
    groceries.insert(2, "Blueberries")
    
   
    groceries.pop() 
    

    groceries.pop(0) 
    

    n = len(groceries)
    for i in range(n):
        print(f"{groceries[i]} located in {hex(id(groceries[i]))}")

if __name__ == "__main__":
    main()