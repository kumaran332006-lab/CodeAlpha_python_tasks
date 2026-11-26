import csv

# Hardcoded stock prices (USD) - edit or add tickers as needed
prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145,
}

print("Stock Portfolio Tracker")
print("Available stocks:", ", ".join(f"{k}: ${v}" for k, v in prices.items()))
print("Type 'done' when you finish entering stocks.\n")

items = []  # each item will be a tuple: (ticker, qty, price, subtotal)
total = 0

while True:
    symbol = input("Stock symbol (or 'done'): ").strip().upper()
    if symbol == "DONE":
        break

    if symbol not in prices:
        print("Unknown stock symbol. Try one from the list above.")
        continue

    raw_qty = input(f"How many shares of {symbol}? ").strip()
    if not raw_qty.isdigit() or int(raw_qty) <= 0:
        print("Please enter a positive whole number.")
        continue

    qty = int(raw_qty)
    price = prices[symbol]
    subtotal = price * qty
    total += subtotal
    items.append((symbol, qty, price, subtotal))
    print(f"Added {qty} x {symbol} -> ${subtotal}")

if not items:
    print("\nNo stocks added.")
    raise SystemExit

print("\n--- Summary ---")
for symbol, qty, price, subtotal in items:
    print(f"{symbol} | qty: {qty} | price: ${price} | subtotal: ${subtotal}")
print(f"Total investment: ${total}")

save = input("\nSave result to a file? (txt / csv / n): ").strip().lower()

if save == "txt":
    with open("portfolio_summary.txt", "w", encoding="utf-8") as f:
        for symbol, qty, price, subtotal in items:
            f.write(f"{symbol}: {qty} x ${price} = ${subtotal}\n")
        f.write(f"\nTotal investment: ${total}\n")
    print("Saved to portfolio_summary.txt")

elif save == "csv":
    with open("portfolio_summary.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock", "Quantity", "Price", "Subtotal"])
        for symbol, qty, price, subtotal in items:
            writer.writerow([symbol, qty, price, subtotal])
        writer.writerow(["TOTAL", "", "", total])
    print("Saved to portfolio_summary.csv")

else:
    print("Done without saving a file.")