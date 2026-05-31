from static_array import StaticArray
from dynamic_array import DynamicArray

print("Static")
groceries = StaticArray(6)
for item in ["Jeruk", "Rambutan", "Apel", "Semangka", "Nangka"]:
    groceries.append(item)
print("Initial:", groceries)

print("\n Dynamic ")
da = DynamicArray()
for i in range(1, 12):
    da.push_back(i)
print("After push_back 1..11:", da)
