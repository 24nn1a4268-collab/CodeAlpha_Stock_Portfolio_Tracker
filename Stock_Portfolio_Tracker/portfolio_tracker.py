# Step 1: Create a dictionary of stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 135
}

# Step 2: Initialize total investment
total_investment = 0

# Step 3: Create a dictionary to store the user's portfolio
portfolio = {}

# Step 4: Ask the user how many different stocks they own
num_stocks = int(input("Enter the number of different stocks: "))

# Step 5: Get stock names and quantities
for i in range(num_stocks):

    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        portfolio[stock_name] = quantity
    else:
        print("Stock not available in the price list.")

# Step 6: Calculate total investment
print("\n----- Portfolio Summary -----")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(f"{stock}: {quantity} shares × ${price} = ${investment}")

# Step 7: Display total investment
print("-----------------------------")
print(f"Total Investment Value = ${total_investment}")

# Step 8: Save the result into a text file
file = open("portfolio.txt", "w")

file.write("Portfolio Summary\n")
file.write("----------------------\n")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    file.write(f"{stock}: {quantity} shares x ${price} = ${investment}\n")

file.write("----------------------\n")
file.write(f"Total Investment = ${total_investment}")

file.close()

print("\nPortfolio saved successfully in 'portfolio.txt'")