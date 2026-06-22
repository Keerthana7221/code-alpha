"""Stock Portfolio Tracker

A menu-driven Python application that calculates investment values
using a hardcoded stock price dictionary, validates input, displays
an investment summary, and saves the report to a TXT file.
"""

from datetime import datetime


def get_stock_prices():
    """Return a hardcoded dictionary of stock prices."""
    return {
        "AAPL": 180.92,
        "MSFT": 334.80,
        "GOOGL": 135.78,
        "AMZN": 134.50,
        "TSLA": 287.60,
        "NFLX": 520.25,
        "META": 430.10,
    }


def display_menu():
    """Show the menu options for the user."""
    print("\n=== Stock Portfolio Tracker ===")
    print("1. Add a stock position")
    print("2. View portfolio summary")
    print("3. Save report to TXT file")
    print("4. Reset portfolio")
    print("5. Exit")


def get_positive_integer(prompt):
    """Get a positive integer from the user with validation."""
    while True:
        try:
            value = int(input(prompt).strip())
            if value <= 0:
                raise ValueError("Quantity must be a positive integer.")
            return value
        except ValueError as error:
            print(f"Invalid input: {error}")


def get_stock_choice(stock_prices):
    """Get a valid stock symbol from the user."""
    available = ", ".join(sorted(stock_prices.keys()))
    print(f"Available stocks: {available}")
    while True:
        stock = input("Enter stock symbol: ").upper().strip()
        if stock in stock_prices:
            return stock
        print("Invalid stock symbol. Please choose from the available list.")


def add_stock_position(stock_prices, portfolio):
    """Add or update a stock position in the portfolio."""
    stock = get_stock_choice(stock_prices)
    quantity = get_positive_integer(f"Enter the number of shares for {stock}: ")
    portfolio[stock] = portfolio.get(stock, 0) + quantity
    print(f"Added {quantity} shares of {stock} to your portfolio.")


def calculate_portfolio_value(portfolio, stock_prices):
    """Calculate and return the value for each position and the total."""
    breakdown = []
    total_value = 0.0
    for stock, quantity in portfolio.items():
        price = stock_prices.get(stock, 0.0)
        position_value = price * quantity
        breakdown.append((stock, quantity, price, position_value))
        total_value += position_value
    return breakdown, total_value


def generate_report(portfolio, stock_prices):
    """Generate a detailed investment report as a multiline string."""
    if not portfolio:
        return "No stock positions have been added yet."

    breakdown, total_value = calculate_portfolio_value(portfolio, stock_prices)
    lines = ["Stock Portfolio Investment Summary", "===============================\n"]
    lines.append(f"Report Date: {datetime.now():%Y-%m-%d %H:%M:%S}\n")
    lines.append("Stock | Quantity | Price per Share (USD) | Position Value (USD)")
    lines.append("----- | -------- | --------------------- | -------------------")

    for stock, quantity, price, value in breakdown:
        lines.append(f"{stock:5} | {quantity:8d} | {price:21.2f} | {value:19.2f}")

    lines.append("\n")
    lines.append(f"Total Portfolio Value: ${total_value:,.2f}")
    return "\n".join(lines)


def save_report(report_text, filename="portfolio_report.txt"):
    """Save the investment report text to a TXT file."""
    try:
        with open(filename, "w", encoding="utf-8") as file_handle:
            file_handle.write(report_text)
        print(f"Report saved successfully to {filename}.")
    except OSError as error:
        print(f"Failed to save report: {error}")


def view_portfolio_summary(portfolio, stock_prices):
    """Display the current portfolio summary to the console."""
    report = generate_report(portfolio, stock_prices)
    print("\n" + report)


def reset_portfolio(portfolio):
    """Clear all stock positions from the portfolio."""
    portfolio.clear()
    print("Portfolio has been reset. All positions removed.")


def main():
    """The main program loop that handles the menu and user actions."""
    stock_prices = get_stock_prices()
    portfolio = {}

    while True:
        display_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_stock_position(stock_prices, portfolio)
        elif choice == "2":
            view_portfolio_summary(portfolio, stock_prices)
        elif choice == "3":
            report_text = generate_report(portfolio, stock_prices)
            if portfolio:
                save_report(report_text)
            else:
                print("Cannot save an empty portfolio report. Add stocks first.")
        elif choice == "4":
            reset_portfolio(portfolio)
        elif choice == "5":
            print("Exiting Stock Portfolio Tracker. Goodbye!")
            break
        else:
            print("Invalid menu option. Please choose a number between 1 and 5.")


if __name__ == "__main__":
    main()
