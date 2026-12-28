# Iterating using keys(), values() and items()
scores = {"Dara": 80, "Sokha": 45, "Bopha": 90}
print("Keys:")
for name in scores.keys():
    print(name)
print("Values:")
for score in scores.values():
    print(score)
print("Keys and values:")
for name, score in scores.items():
    print(name, score)