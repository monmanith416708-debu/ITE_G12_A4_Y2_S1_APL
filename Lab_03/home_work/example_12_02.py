# Set operations
coding = {"Dara", "Sokha"}
robotics = {"Sokha", "Bopha"}
print("Union:", sorted(coding | robotics))
print("Intersection:", sorted(coding & robotics))
print("Difference:", sorted(coding - robotics))
coding.add("Vicheka")
coding.discard("Dara")
print("Updated coding club:", sorted(coding))