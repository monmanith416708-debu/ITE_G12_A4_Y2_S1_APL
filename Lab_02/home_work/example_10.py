#  While loops and input validation
amount = int(input("Enter top-up amount (KHR): "))
while amount <= 0:
    print("Invalid amount.")
    amount = int(input("Enter top-up amount again: "))
print("Accepted:", amount, "KHR")
