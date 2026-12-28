# Functions with collections
def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)
scores = [80, 90, 85]
result = calculate_average(scores)
print("Average:", result)