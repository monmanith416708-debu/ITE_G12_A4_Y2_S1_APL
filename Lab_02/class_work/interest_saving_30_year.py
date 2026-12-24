# We have 50$ and we save with interest rate = 5.6% per year
# We want to know the total amount in 30 year

principle = 50.00
interest_rate_per_year = 5.6
interest_per_year = 0.00
total_saving = 0.00
for year in range(1,31):
    principle += interest_per_year
    print(principle)
    interest_per_year = principle*interest_rate_per_year/100
    print(interest_per_year)
    total_saving = principle + interest_per_year
    print(total_saving)