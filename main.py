"""
CodeAlpha Python Programming Internship - Task 2: Stock Portfolio Tracker
A console-based stock portfolio tracker using hardcoded stock prices,
dictionaries, arithmetic calculations, and CSV/TXT file handling.
"""

import csv
import os
from datetime import datetime
from typing import Dict, List, Optional, Tuple, Union

# Predefined dictionary of stock ticker symbols and their fixed prices in USD
STOCK_PRICES: Dict[str, float] = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "MSFT": 420.00,
    "GOOG": 175.00,
    "AMZN": 185.00,
}


def display_banner() -> None:
    """Display the application title banner."""
    print("=" * 58)
    print("           CODEALPHA STOCK PORTFOLIO TRACKER")
    print("=" * 58)


def display_available_stocks(prices: Dict[str, float] = STOCK_PRICES) -> None:
    """Print the predefined list of available stocks and their unit prices."""
    print("\nAvailable Stocks & Fixed Prices:")
    print("-" * 34)
    print(f"{'Ticker':<12}{'Price (USD)':>18}")
    print("-" * 34)
    for symbol, price in prices.items():
        price_str = f"${price:,.2f}"
        print(f"{symbol:<12}{price_str:>18}")
    print("-" * 34)


def validate_stock_symbol(
    raw_symbol: str, prices: Dict[str, float] = STOCK_PRICES
) -> Optional[str]:
    """
    Validate and normalize a stock ticker symbol.

    Returns the uppercase ticker if valid, or None otherwise.
    """
    symbol = raw_symbol.strip().upper()
    if not symbol or symbol not in prices:
        return None
    return symbol


def validate_quantity(raw_quantity: str) -> Optional[int]:
    """
    Validate that the entered stock quantity is a positive whole integer.

    Returns the integer quantity if valid, or None otherwise.
    """
    cleaned = raw_quantity.strip()
    if not cleaned:
        return None
    try:
        quantity = int(cleaned)
    except ValueError:
        return None
    if quantity <= 0:
        return None
    return quantity


def add_stock_to_portfolio(
    portfolio: Dict[str, int],
    symbol: str,
    quantity: int,
    prices: Dict[str, float] = STOCK_PRICES,
) -> None:
    """Add validated shares of a stock to the portfolio dictionary."""
    if symbol not in prices:
        raise ValueError(f"Unknown stock symbol: {symbol}")
    if quantity <= 0:
        raise ValueError("Quantity must be a positive integer.")
    portfolio[symbol] = portfolio.get(symbol, 0) + quantity


def calculate_portfolio_breakdown(
    portfolio: Dict[str, int], prices: Dict[str, float] = STOCK_PRICES
) -> Tuple[List[Dict[str, Union[float, int, str]]], float]:
    """
    Calculate per-stock investment values and total portfolio value.

    Returns a tuple of (line_items, total_investment).
    """
    items: List[Dict[str, Union[float, int, str]]] = []
    total_investment = 0.0

    for symbol, quantity in portfolio.items():
        unit_price = prices[symbol]
        stock_total = round(unit_price * quantity, 2)
        total_investment += stock_total
        items.append(
            {
                "symbol": symbol,
                "quantity": quantity,
                "unit_price": unit_price,
                "total_value": stock_total,
            }
        )

    total_investment = round(total_investment, 2)
    return items, total_investment


def format_portfolio_summary(
    portfolio: Dict[str, int], prices: Dict[str, float] = STOCK_PRICES
) -> str:
    """Build a formatted text table summarizing the current portfolio."""
    if not portfolio:
        return "\nYour portfolio is currently empty. Add stocks to view a summary."

    items, grand_total = calculate_portfolio_breakdown(portfolio, prices)
    lines = [
        "",
        "=" * 64,
        "                      PORTFOLIO SUMMARY",
        "=" * 64,
        f"{'Stock':<10}{'Qty':>8}{'Price ($)':>14}{'Total ($)':>16}{'Share (%)':>14}",
        "-" * 64,
    ]

    for item in items:
        total_val = float(item["total_value"])
        share_pct = (total_val / grand_total * 100) if grand_total > 0 else 0.0
        lines.append(
            f"{item['symbol']:<10}"
            f"{item['quantity']:>8}"
            f"{item['unit_price']:>14,.2f}"
            f"{total_val:>16,.2f}"
            f"{share_pct:>13.1f}%"
        )

    total_str = f"${grand_total:,.2f}"
    lines.extend(
        [
            "-" * 64,
            f"{'TOTAL PORTFOLIO INVESTMENT:':<32}{total_str:>16}",
            "=" * 64,
        ]
    )
    return "\n".join(lines)


def prompt_add_stocks(
    portfolio: Dict[str, int], prices: Dict[str, float] = STOCK_PRICES
) -> None:
    """Interactively prompt the user to add one or more stocks."""
    display_available_stocks(prices)
    print("Enter stock details below (type 'done' as the ticker to return to menu).")

    while True:
        raw_symbol = input("\nEnter stock ticker (e.g., AAPL) or 'done': ").strip()
        if raw_symbol.lower() == "done":
            break

        symbol = validate_stock_symbol(raw_symbol, prices)
        if symbol is None:
            valid_list = ", ".join(prices.keys())
            print(f"[!] Invalid stock ticker. Choose from: {valid_list}")
            continue

        while True:
            raw_qty = input(f"Enter quantity of {symbol} shares: ")
            quantity = validate_quantity(raw_qty)
            if quantity is not None:
                break
            print("[!] Invalid quantity. Please enter a positive whole number (e.g., 5).")

        add_stock_to_portfolio(portfolio, symbol, quantity, prices)
        investment = prices[symbol] * quantity
        print(
            f"[+] Added {quantity} share(s) of {symbol} "
            f"(${prices[symbol]:,.2f} each = ${investment:,.2f})."
        )


def save_portfolio_csv(
    portfolio: Dict[str, int],
    filepath: str,
    prices: Dict[str, float] = STOCK_PRICES,
) -> str:
    """Save the portfolio breakdown and grand total to a CSV file."""
    if not portfolio:
        raise ValueError("Cannot save an empty portfolio.")

    items, grand_total = calculate_portfolio_breakdown(portfolio, prices)
    abs_path = os.path.abspath(filepath)

    with open(abs_path, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Stock", "Quantity", "Unit Price (USD)", "Total Investment (USD)"])
        for item in items:
            writer.writerow(
                [
                    item["symbol"],
                    item["quantity"],
                    f"{item['unit_price']:.2f}",
                    f"{item['total_value']:.2f}",
                ]
            )
        writer.writerow([])
        writer.writerow(["TOTAL PORTFOLIO INVESTMENT", "", "", f"{grand_total:.2f}"])

    return abs_path


def save_portfolio_txt(
    portfolio: Dict[str, int],
    filepath: str,
    prices: Dict[str, float] = STOCK_PRICES,
) -> str:
    """Save the formatted portfolio summary to a plain text file."""
    if not portfolio:
        raise ValueError("Cannot save an empty portfolio.")

    summary = format_portfolio_summary(portfolio, prices)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    abs_path = os.path.abspath(filepath)

    with open(abs_path, mode="w", encoding="utf-8") as txt_file:
        txt_file.write(f"Generated on: {timestamp}\n")
        txt_file.write(summary.lstrip("\n") + "\n")

    return abs_path


def prompt_save_portfolio(
    portfolio: Dict[str, int], prices: Dict[str, float] = STOCK_PRICES
) -> None:
    """Prompt the user to choose CSV or TXT format and save the portfolio."""
    if not portfolio:
        print("\n[!] Your portfolio is empty. Add at least one stock before saving.")
        return

    print("\nChoose export format:")
    print("  1. CSV (.csv)")
    print("  2. TXT (.txt)")
    choice = input("Select format (1 or 2): ").strip().lower()

    if choice in ("1", "csv"):
        ext = "csv"
        default_name = "portfolio_summary.csv"
    elif choice in ("2", "txt"):
        ext = "txt"
        default_name = "portfolio_summary.txt"
    else:
        print("[!] Invalid format choice. Returning to main menu.")
        return

    custom_name = input(
        f"Enter filename (press Enter for '{default_name}'): "
    ).strip()
    filename = custom_name if custom_name else default_name

    # Append expected extension if the user omitted it
    if not filename.lower().endswith(f".{ext}"):
        filename = f"{filename}.{ext}"

    # Prevent accidental path traversal outside the current working directory
    safe_filename = os.path.basename(filename)
    if not safe_filename or safe_filename in (".", ".."):
        print("[!] Invalid filename provided.")
        return

    try:
        if ext == "csv":
            saved_path = save_portfolio_csv(portfolio, safe_filename, prices)
        else:
            saved_path = save_portfolio_txt(portfolio, safe_filename, prices)
        print(f"[+] Portfolio saved successfully to: {saved_path}")
    except OSError as exc:
        print(f"[!] Could not save file: {exc}")


def display_menu() -> None:
    """Display main navigation options."""
    print("\nMain Menu:")
    print("  1. View Available Stock Prices")
    print("  2. Add Stocks to Portfolio")
    print("  3. View Portfolio Summary")
    print("  4. Save Portfolio (CSV / TXT)")
    print("  5. Exit")


def main() -> None:
    """Run the interactive Stock Portfolio Tracker console application."""
    portfolio: Dict[str, int] = {}

    try:
        display_banner()
        while True:
            display_menu()
            choice = input("Choose an option (1-5): ").strip()

            if choice == "1":
                display_available_stocks()
            elif choice == "2":
                prompt_add_stocks(portfolio)
            elif choice == "3":
                print(format_portfolio_summary(portfolio))
            elif choice == "4":
                prompt_save_portfolio(portfolio)
            elif choice == "5":
                print("\nThank you for using CodeAlpha Stock Portfolio Tracker. Goodbye!")
                break
            else:
                print("[!] Invalid option. Please enter a number from 1 to 5.")
    except (KeyboardInterrupt, EOFError):
        print("\n\nSession ended. Goodbye!")


if __name__ == "__main__":
    main()
