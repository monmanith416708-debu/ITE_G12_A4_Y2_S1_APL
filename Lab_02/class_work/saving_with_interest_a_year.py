# Principal in fixed = 50$ per month
# Interest Rate = 3% per year
# We save 50 $ in a month for a year with Interest Rate 3% per year
# We want to know the total saving in a year

principal = 50.00
interest_rate_per_year = 3.00
interest_rate_per_month = 0.25
total_saving = 0.00
interest = 0.00
for month in range(1,13):
    print(f"<===== In Month {month} =====>")
    principal += interest
    print(f"Principle : ${principal:,.2f}")
    interest = principal*interest_rate_per_month/100
    print(f"Interest : ${interest:,.2f}")
    total_saving += principal
print(f"A Year Total saving : ${total_saving:,.2f}")