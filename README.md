# CodeAlpha Stock Portfolio Tracker

A clean, console-based **Stock Portfolio Tracker** built in Python as Task 2 of the **CodeAlpha Python Programming Internship**.

## Project Description

This application helps users track stock investments using a predefined dictionary of fixed stock prices (`AAPL`, `TSLA`, `MSFT`, `GOOG`, `AMZN`). Users can add multiple stocks and share quantities, validate all inputs, view a formatted portfolio summary with per-stock totals and allocation percentages, and export results to **CSV** or **TXT** files.

## Features

- **Predefined Stock Dictionary**: Uses hardcoded USD prices for `AAPL`, `TSLA`, `MSFT`, `GOOG`, and `AMZN` (no external or paid APIs).
- **Multi-Stock Entry & Accumulation**: Add multiple stocks in one session; adding the same ticker again accumulates shares automatically.
- **Strict Input Validation**: Case-insensitive ticker validation and positive whole-number share validation with clear error messages.
- **Portfolio Calculations**: Computes per-stock investment, allocation share (%), and total portfolio value.
- **Formatted Console Summary**: Displays a clean tabular breakdown in the terminal.
- **CSV & TXT Export**: Saves portfolio summaries cleanly via Python's `csv` and file-handling modules with safe filename handling.
- **Unit Tested**: Covered by automated `unittest` cases for validation, arithmetic, formatting, and file exports.

## Technologies Used

- **Language**: Python 3.8+ (tested on Python 3.12.10)
- **Standard Library Modules**: `csv`, `datetime`, `os`, `typing`, `unittest`

## Installation Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/Aishu2402-wagh/CodeAlpha_StockPortfolioTracker.git
   cd CodeAlpha_StockPortfolioTracker
   ```
2. Ensure Python 3.8 or higher is installed:
   ```bash
   python --version
   ```
3. *(Optional)* No external packages are required (`requirements.txt` uses standard library only).

## How to Run the Project

Run the tracker:
```bash
python main.py
```

Run the unit tests:
```bash
python -m unittest discover -s tests -v
```

## Sample Output

```text
==========================================================
           CODEALPHA STOCK PORTFOLIO TRACKER
==========================================================

Main Menu:
  1. View Available Stock Prices
  2. Add Stocks to Portfolio
  3. View Portfolio Summary
  4. Save Portfolio (CSV / TXT)
  5. Exit
Choose an option (1-5): 2
...
Enter stock ticker (e.g., AAPL) or 'done': aapl
Enter quantity of AAPL shares: 4
[+] Added 4 share(s) of AAPL ($180.00 each = $720.00).

Enter stock ticker (e.g., AAPL) or 'done': TSLA
Enter quantity of TSLA shares: 2
[+] Added 2 share(s) of TSLA ($250.00 each = $500.00).

Enter stock ticker (e.g., AAPL) or 'done': msft
Enter quantity of MSFT shares: 1
[+] Added 1 share(s) of MSFT ($420.00 each = $420.00).

Enter stock ticker (e.g., AAPL) or 'done': done

================================================================
                      PORTFOLIO SUMMARY
================================================================
Stock          Qty     Price ($)       Total ($)     Share (%)
----------------------------------------------------------------
AAPL             4        180.00          720.00         43.9%
TSLA             2        250.00          500.00         30.5%
MSFT             1        420.00          420.00         25.6%
----------------------------------------------------------------
TOTAL PORTFOLIO INVESTMENT:            $1,640.00
================================================================
```

## Screenshots

![Stock Portfolio Tracker Demo](screenshots/portfolio_demo.png)
