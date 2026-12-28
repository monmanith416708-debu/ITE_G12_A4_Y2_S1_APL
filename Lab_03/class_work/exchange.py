
moneys = [5, 2, 25, 75, 50, 1]
exchange_rate = 4100

amount = [money * exchange_rate for money in moneys if money * exchange_rate >= 200000]
print(amount)
amount = [money * exchange_rate if money * exchange_rate >= 200000 else 0 for money in moneys]
print(amount)