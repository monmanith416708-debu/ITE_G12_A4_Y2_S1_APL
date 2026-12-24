scores = [45, 55, 60, 99, 37, 42, 51]
grades = ["fail" if score < 50  else "pass" for score in scores ]
print(grades)