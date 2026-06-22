# Stock Portfolio Tracker

A Python command-line application for tracking stock investments using a hardcoded dictionary of stock prices. The program accepts stock symbols and quantities, validates input, computes position values, displays a portfolio summary, and saves an investment report to a TXT file.

## Project Abstract

The Stock Portfolio Tracker is a beginner-friendly Python project that helps users monitor theoretical stock holdings using fixed share prices. It focuses on input validation, modular structure, exception handling, and persistent report generation.

## Introduction

Investors and learners often need a simple way to calculate portfolio value. This project simulates a stock portfolio tracker where users can enter stock symbols and quantity, review their investment summary, and save the results.

## Objectives

- Use a hardcoded dictionary for stock prices.
- Accept stock names and quantities from the user.
- Compute the value of each stock position.
- Calculate the total portfolio value.
- Validate all user inputs.
- Display a detailed investment summary.
- Save the report to a TXT file.
- Use modular functions and exception handling.
- Provide a menu-driven interface.

## Algorithm

1. Load a hardcoded dictionary of stock prices.
2. Display a menu to the user.
3. Accept a stock symbol and quantity.
4. Validate the stock symbol and quantity.
5. Add the entry to the portfolio.
6. Calculate each position's value and the total portfolio value.
7. Display the investment summary.
8. Save the report to a TXT file upon request.
9. Allow resetting the portfolio or exiting the program.

## Complete Python Source Code

See `portfolio_tracker.py`.

## Sample Input / Output

Example run:

```
=== Stock Portfolio Tracker ===
1. Add a stock position
2. View portfolio summary
3. Save report to TXT file
4. Reset portfolio
5. Exit
Select an option (1-5): 1
Available stocks: AAPL, AMZN, GOOGL, META, MSFT, NFLX, TSLA
Enter stock symbol: AAPL
Enter the number of shares for AAPL: 10
Added 10 shares of AAPL to your portfolio.

=== Stock Portfolio Tracker ===
1. Add a stock position
2. View portfolio summary
3. Save report to TXT file
4. Reset portfolio
5. Exit
Select an option (1-5): 2

Stock Portfolio Investment Summary
===============================

Report Date: 2026-06-22 12:34:56

Stock | Quantity | Price per Share (USD) | Position Value (USD)
----- | -------- | --------------------- | -------------------
AAPL  |       10 |                180.92 |            1,809.20

Total Portfolio Value: $1,809.20
```

## DSA Concepts Used

- Arrays / Lists: Used for portfolio breakdown formatting.
- Dictionaries: Used to store stock prices and portfolio holdings.
- Iteration: Looping through menu selections and portfolio entries.

## Time Complexity Analysis

- Adding a stock position: O(1) for dictionary lookup and updates.
- Calculating portfolio value: O(n), where n is the number of unique positions.
- Generating report: O(n) to format each position.
- Saving report: O(n) to write the report text.

## Testing Cases

1. Add a valid stock symbol and positive quantity.
2. Add the same stock twice and verify quantities are cumulative.
3. Request summary before adding any stocks.
4. Enter an invalid stock symbol and verify the prompt repeats.
5. Enter nonnumeric or negative quantities and verify validation.
6. Save a report after adding positions.
7. Reset the portfolio and confirm empty summary.

## Future Enhancements

- Add real-time stock price API integration.
- Support fractional share quantities.
- Add buy/sell transaction history.
- Persist portfolio data between sessions.
- Provide charts or visual summaries.

## How to Run

1. Open a terminal in the project folder.
2. Run `python portfolio_tracker.py`.
3. Choose menu options and follow prompts.
