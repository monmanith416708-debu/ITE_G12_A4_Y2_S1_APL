# Collecting user input into a list
scores = []
for i in range(3):
    print("Student", i + 1)
    score = int(input("Enter score: "))
    scores.append(score)
print("All scores:", scores)