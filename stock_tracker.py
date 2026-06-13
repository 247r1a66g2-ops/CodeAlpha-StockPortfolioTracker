stock_prices = {
    "TCS": 3500,
    "INFY": 1600,
    "WIPRO": 450,
    "HCL": 1400,
    "RELIANCE": 2900
}

total_value = 0

print("Stock Portfolio Tracker")
print("-----------------------")

for stock in stock_prices:
    quantity = int(input(f"Enter quantity of {stock}: "))
    value = quantity * stock_prices[stock]
    total_value += value

print("\nTotal Portfolio Value: ₹", total_value)