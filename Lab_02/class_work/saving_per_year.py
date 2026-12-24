saving_per_month = 0.00
total_saving = 0.00
print("<===== A Year Saving Plan =====>")
for month in range(1,13,1):
    print(f"<===== Month{month} =====>")
    saving_per_month = float(input("Enter your saving Amount:$"))
    total_saving += saving_per_month
    print(f"<===== Month{month} =====>")
    print(f"Saving amount : ${saving_per_month}")
    print(f"Total in {month} months : ${total_saving}")
    # if month == 12:
print(f"A year saving : $ {total_saving}")
