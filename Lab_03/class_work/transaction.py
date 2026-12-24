transactions = [-3, 2, 10, -4, 25, 50, -8]
deposite = [money for money in transactions if money > 0]
withdraw = [money for money in transactions if money < 0]
balance = [sum(deposite) + sum(withdraw)]
print(f"Deposite:{deposite}")
print(f"Withdraw:{withdraw}")
print(f"Balance:{sum(transactions)}")
print(f"Balance:{balance}")

