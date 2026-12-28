# Returning a new collection
def get_passing_scores(scores):
    passing_scores = []
    for score in scores:
        if score >= 50:
            passing_scores.append(score)
    return passing_scores
scores = [45, 80, 50, 35, 90]
print("Passing scores:", get_passing_scores(scores))