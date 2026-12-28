exchange_rate = {
    "khmer" : 4100.00
}
print("Currency change from USD to KHQR")
amount_usd = float(input("Enter amount in USD:$"))
amount_khqr = amount_usd * exchange_rate["khmer"]
print(f"Amount in KHQR:{amount_khqr}៛")
