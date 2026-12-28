# Adding, updating and removing list elements
items = ["Rice", "Milk", "Eggs"]
items.append("Bread")
print("After append:", items)
items.insert(1, "Fruit")
print("After insert:", items)
items[0] = "Noodles"
print("After update:", items)
items.remove("Milk")
print("After remove:", items)
items.sort()
print("After sort:", items)