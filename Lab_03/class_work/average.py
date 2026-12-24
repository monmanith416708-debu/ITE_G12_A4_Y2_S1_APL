scores = [[99, 60, 75], [50, 45, 90], [55, 77, 66]]
total = []
average = []
for score in scores:
    total.append(sum(score))
    average.append(sum(score) / len(score))
print(total)
print(average)

# comprehension_list
total = [sum(score) for score in scores]
average = [sum(score) / len(score) for score in scores]
print(total)
print(average)

# if i don't wanna use build-in
Total = 0.00
for score in scores:
    for i in score:
        Total += i
total.append(Total)
print(total)
        