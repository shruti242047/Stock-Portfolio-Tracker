# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 420,
    "AMZN": 185
}

total_investment = 0
portfolio = []

print("=" * 50)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 50)

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

# Number of different stocks
try:
    number_of_stocks = int(input("\nHow many stocks do you want to enter? "))

    for i in range(number_of_stocks):
        print(f"\n--- Stock {i + 1} ---")

        stock_name = input("Enter stock name: ").upper()

        # Check if stock exists
        if stock_name not in stock_prices:
            print("Stock not available. Please choose from the available stocks.")
            continue

        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue

            price = stock_prices[stock_name]
            investment = price * quantity

            total_investment += investment

            portfolio.append({
                "stock": stock_name,
                "quantity": quantity,
                "price": price,
                "investment": investment
            })

        except ValueError:
            print("Please enter a valid quantity.")

    # Display portfolio
    print("\n" + "=" * 65)
    print("             YOUR STOCK PORTFOLIO")
    print("=" * 65)

    if portfolio:
        print(f"{'Stock':<12}{'Quantity':<12}{'Price':<15}{'Investment':<15}")
        print("-" * 65)

        for item in portfolio:
            print(
                f"{item['stock']:<12}"
                f"{item['quantity']:<12}"
                f"${item['price']:<14}"
                f"${item['investment']:<14}"
            )

        print("-" * 65)
        print(f"Total Investment: ${total_investment}")

        # Optional file saving
        save = input("\nDo you want to save the result to a file? (yes/no): ").lower()

        if save == "yes":
            with open("portfolio.txt", "w") as file:
                file.write("STOCK PORTFOLIO TRACKER\n")
                file.write("=" * 50 + "\n")

                for item in portfolio:
                    file.write(
                        f"{item['stock']} | "
                        f"Quantity: {item['quantity']} | "
                        f"Price: ${item['price']} | "
                        f"Investment: ${item['investment']}\n"
                    )

                file.write("=" * 50 + "\n")
                file.write(f"Total Investment: ${total_investment}\n")

            print("Portfolio saved successfully as portfolio.txt")

    else:
        print("No stocks were added to the portfolio.")

except ValueError:
    print("Please enter a valid number.")