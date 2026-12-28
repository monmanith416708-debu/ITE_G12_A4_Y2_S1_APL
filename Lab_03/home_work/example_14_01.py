# Nested collections
scores = [[80, 90], [75, 85]]
print("First student's second score:", scores[0][1])
for student_scores in scores:
    for score in student_scores:
        print(score)