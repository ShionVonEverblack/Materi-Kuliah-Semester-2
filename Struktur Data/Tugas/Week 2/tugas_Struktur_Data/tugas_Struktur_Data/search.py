groceries = ["Apples", "Bananas", "Cucumbers", "Dates", "Elderberries"]
search_fruit = "Dates"
found = False

# Loop manual mirip dengan "for (const auto& fruit : groceries)"
for fruit in groceries:
    if fruit == search_fruit:
        found = True
        break

if found:
    print(f"{search_fruit} is in the array.")
else:
    print(f"{search_fruit} is not in the array.")