# A list of dictionaries
students = [
{"name": "Dara", "score": 80},
{"name": "Sokha", "score": 45},
{"name": "Bopha", "score": 90}
]
for student in students:
    name = student["name"]
    score = student["score"]
    if score >= 50:
        print(name, score, "Pass")
    else:
        print(name, score, "Fail")