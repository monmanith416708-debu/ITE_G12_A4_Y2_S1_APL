# Sets
participants = ["Dara", "Sokha", "Dara", "Bopha"]
unique_participants = set(participants)
print("Original count:", len(participants))
print("Unique count:", len(unique_participants))
for name in sorted(unique_participants):
    print(name)