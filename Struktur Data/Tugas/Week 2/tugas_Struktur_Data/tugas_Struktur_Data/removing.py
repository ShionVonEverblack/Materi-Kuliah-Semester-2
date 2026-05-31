groceries = ["Apples", "Bananas", "Cucumbers", "Dates", "Elderberries"]
size = len(groceries)
search_fruit = "Cucumbers"

for i in range(size):
    if groceries[i] == search_fruit:
        for j in range(i, size - 1):
            groceries[j] = groceries[j + 1]
    
    print("Item at index " + str(i) + ": " + groceries[i])

print("Current size of groceries array: " + str(size))

groceries[size - 1] = "Figs"

print("After attempting to add Figs:")
for i in range(size):
    print("Item at index " + str(i) + ": " + groceries[i])