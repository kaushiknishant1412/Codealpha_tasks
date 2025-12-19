# Hardcoded stock prices (50+ stocks)
stock_prices = {
    "AAPL": 180, "GOOGL": 140, "MSFT": 420, "AMZN": 170, "TSLA": 250,
    "META": 320, "NVDA": 900, "AMD": 160, "INTC": 45, "IBM": 140,
    "ORCL": 125, "NFLX": 520, "ADBE": 600, "CRM": 270, "UBER": 80,
    "LYFT": 12, "PYPL": 65, "SHOP": 80, "SQ": 70, "COIN": 230,
    "DIS": 105, "V": 290, "MA": 420, "JPM": 190, "BAC": 40,
    "WMT": 170, "TGT": 155, "COST": 660, "HD": 350, "LOW": 220,
    "PEP": 175, "KO": 60, "NKE": 100, "SBUX": 95, "MCD": 295,
    "BA": 210, "CAT": 310, "GE": 150, "F": 12, "GM": 32,
    "SONY": 100, "DELL": 95, "HPQ": 33, "QCOM": 165, "AVGO": 1250,
    "TCS": 3800, "INFY": 1500, "HDFC": 1650, "RELIANCE": 2500, "ITC": 450,
    "HCL": 1700, "WIPRO": 450, "ADANIENT": 2900
}

portfolio = {}

print("Enter stock details (type 'done' to finish):")

# User input loop
while True:
    stock = input("Stock name: ").upper()
    if stock == "DONE":
        break
    
    if stock not in stock_prices:
        print("Stock not found in price list! Please choose a valid stock.")
        continue
    
    qty = int(input("Quantity: "))
    portfolio[stock] = portfolio.get(stock, 0) + qty

# Calculate total investment
total = 0
print("\n----- Portfolio Summary -----")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = qty * price
    total += value
    print(f"{stock}: {qty} x {price} = {value}")

print(f"\nTotal Investment Value = {total}")

# Optional save
choice = input("\nSave result? (txt/csv/no): ").lower()

if choice == "txt":
    with open("portfolio_result.txt", "w") as f:
        for stock, qty in portfolio.items():
            f.write(f"{stock}: {qty} x {stock_prices[stock]}\n")
        f.write(f"Total Investment = {total}\n")
    print("Saved to portfolio_result.txt")

elif choice == "csv":
    with open("portfolio_result.csv", "w") as f:
        f.write("Stock,Quantity,Price,Value\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            f.write(f"{stock},{qty},{price},{qty * price}\n")
        f.write(f"Total,,,{total}\n")
    print("Saved to portfolio_result.csv")

else:
    print("Not saved.")
