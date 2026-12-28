# list_comprehension
# odd or even
A = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = []
odd = []
for i in A:
    if i % 2 == 0:
        even.append(i)
    if i % 2 != 0:
        odd.append(i)
print(f"Even:{even}")
print(f"Odd:{odd}")

even = [i for i in A if i % 2 == 0]
print(even)
odd = [i for i in A if i % 2 != 0]      
print(odd)  