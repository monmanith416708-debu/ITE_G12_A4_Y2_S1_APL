# Adding, updating and removing dictionary entries
student = {"name": "Dara", "age": 20, "score": 85}
student["score"] = 90
student["class"] = "M1"
print("Updated:", student)
student.pop("age")
print("After removal:", student)
print("Email:", student.get("email", "Not provided"))