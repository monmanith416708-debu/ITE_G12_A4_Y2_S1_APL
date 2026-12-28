# Traditional loops and list comprehensions
squares = []
for number in range(1, 6):
    squares.append(number * number)
print("Traditional loop:", squares)
squares = [number * number for number in range(1, 6)]
print("List comprehension:", squares)