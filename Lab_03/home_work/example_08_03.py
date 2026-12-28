# Calculating a total and average
scores = [80, 90, 85]
total = 0
for score in scores:
    total += score
average = total / len(scores)
print("Total:", total)
print("Average:", average)
print("Total using sum():", sum(scores))
print("Highest:", max(scores))
print("Lowest:", min(scores))