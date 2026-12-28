# Lists with loops and conditions
scores = [45, 80, 50, 35, 90]
passed = 0
for score in scores:
    if score >= 50:
        print("Passing score:", score)
        passed += 1
print("Students passed:", passed)