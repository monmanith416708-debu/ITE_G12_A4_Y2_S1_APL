exchange_rate = {
    "khmer" : 4100.00,
    "japan" : 2100.00
}
print("Currency change from USD to KHQR")
amount_usd = float(input("Enter amount in USD:$"))
amount_khqr = amount_usd * exchange_rate["khmer"]
amount_jp = amount_usd * exchange_rate["japan"]
print(f"Amount in KHQR:៛{amount_khqr}")
print(f"Amount in Japan:{amount_jp}")
print(type(exchange_rate["khmer"]))