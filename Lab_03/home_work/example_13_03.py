# Filtering a list using a condition
scores = [45, 80, 50, 35, 90]
passing_scores = []
for score in scores:
    if score >= 50:
        passing_scores.append(score)
print("Traditional loop:", passing_scores)
passing_scores = [score for score in scores if score >= 50]
print("List comprehension:", passing_scores)