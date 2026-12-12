"""
InternCircle Project 03
Personal Expense Tracker with CSV

Python 3.10+ | Standard-library modules only
"""

import csv
from datetime import datetime
from pathlib import Path

FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun", "Health", "Shopping", "Other"]

# ---------- Terminal styling ----------
RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
MAGENTA = "\033[95m"


def heading(title):
    print(f"\n{CYAN}{BOLD}{'═' * 68}{RESET}")
    print(f"{BOLD}{title.center(68)}{RESET}")
    print(f"{CYAN}{'═' * 68}{RESET}")


def ensure_file():
    """Create the CSV file with its header if it does not exist."""
    if not FILE.exists():
        with FILE.open("w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()


def load_expenses():
    """Load all saved expense rows from the CSV file."""
    ensure_file()
    try:
        with FILE.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except (OSError, csv.Error) as error:
        print(f"{RED}Could not read expenses: {error}{RESET}")
        return []


def save_expense(row):
    """Append one expense to the CSV file."""
    ensure_file()
    try:
        with FILE.open("a", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writerow(row)
        return True
    except (OSError, csv.Error) as error:
        print(f"{RED}Could not save expense: {error}{RESET}")
        return False


def get_valid_date():
    while True:
        value = input(f"{BLUE}Date (YYYY-MM-DD): {RESET}").strip()
        try:
            datetime.strptime(value, "%Y-%m-%d")
            return value
        except ValueError:
            print(f"{RED}Invalid date. Example: 2026-12-05{RESET}")


def get_valid_amount():
    while True:
        value = input(f"{BLUE}Amount: {RESET}").strip()
        try:
            amount = float(value)
            if amount <= 0:
                print(f"{RED}Amount must be greater than zero.{RESET}")
                continue
            return f"{amount:.2f}"
        except ValueError:
            print(f"{RED}Enter a valid number, such as 250 or 120.50.{RESET}")


def add_expense():
    heading("ADD NEW EXPENSE")
    date = get_valid_date()

    print("\nAvailable categories:", ", ".join(CATEGORIES))
    category = input(f"{BLUE}Category: {RESET}").strip().title()
    while not category:
        print(f"{RED}Category cannot be empty.{RESET}")
        category = input(f"{BLUE}Category: {RESET}").strip().title()

    description = input(f"{BLUE}Description: {RESET}").strip()
    while not description:
        print(f"{RED}Description cannot be empty.{RESET}")
        description = input(f"{BLUE}Description: {RESET}").strip()

    amount = get_valid_amount()
    row = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount,
    }

    if save_expense(row):
        print(f"\n{GREEN}{BOLD}Expense saved successfully!{RESET}")


def show_expenses(rows, title="ALL EXPENSES"):
    heading(title)
    if not rows:
        print(f"{YELLOW}No expenses found.{RESET}")
        return

    print(f"{'DATE':<13}{'CATEGORY':<16}{'DESCRIPTION':<27}{'AMOUNT':>12}")
    print("-" * 68)
    for row in rows:
        try:
            amount = float(row["amount"])
        except (ValueError, KeyError):
            amount = 0.0
        print(
            f"{row.get('date', ''):<13}"
            f"{row.get('category', '')[:15]:<16}"
            f"{row.get('description', '')[:26]:<27}"
            f"{amount:>12.2f}"
        )
    print("-" * 68)
    total = sum(float(row["amount"]) for row in rows)
    print(f"{'TOTAL':<56}{total:>12.2f}")


def view_expenses():
    show_expenses(load_expenses())


def filter_expenses():
    heading("FILTER EXPENSES")
    rows = load_expenses()
    if not rows:
        print(f"{YELLOW}No expenses are available to filter.{RESET}")
        return

    print("1. Filter by category")
    print("2. Filter by month")
    choice = input(f"\n{BLUE}Choose filter (1-2): {RESET}").strip()

    if choice == "1":
        category = input("Enter category: ").strip().casefold()
        filtered = [row for row in rows if row["category"].casefold() == category]
        show_expenses(filtered, f"CATEGORY: {category.upper()}")
    elif choice == "2":
        month = input("Enter month (YYYY-MM): ").strip()
        try:
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            print(f"{RED}Invalid month. Use YYYY-MM, for example 2026-12.{RESET}")
            return
        filtered = [row for row in rows if row["date"][:7] == month]
        show_expenses(filtered, f"MONTH: {month}")
    else:
        print(f"{RED}Invalid filter choice.{RESET}")


def show_summary():
    heading("EXPENSE SUMMARY")
    rows = load_expenses()
    if not rows:
        print(f"{YELLOW}No expenses available. Add an expense first.{RESET}")
        return

    totals = {}
    valid_rows = []
    for row in rows:
        try:
            amount = float(row["amount"])
            category = row["category"]
        except (ValueError, KeyError):
            continue
        totals[category] = totals.get(category, 0.0) + amount
        valid_rows.append((amount, row))

    if not valid_rows:
        print(f"{YELLOW}No valid expense records found.{RESET}")
        return

    print(f"{'CATEGORY':<25}{'TOTAL SPENT':>18}")
    print("-" * 43)
    for category, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        print(f"{category:<25}{total:>18.2f}")
    print("-" * 43)

    grand_total = sum(amount for amount, _ in valid_rows)
    biggest_amount, biggest_row = max(valid_rows, key=lambda item: item[0])
    print(f"{BOLD}{'GRAND TOTAL':<25}{grand_total:>18.2f}{RESET}")
    print(f"\n{MAGENTA}Biggest expense:{RESET} {biggest_row['description']} "
          f"({biggest_row['category']}) - {biggest_amount:.2f}")
    print(f"{MAGENTA}Date:{RESET} {biggest_row['date']}")


def main():
    ensure_file()
    while True:
        heading("PERSONAL EXPENSE TRACKER")
        print(f"{CYAN}          Track your spending. Understand your money.{RESET}\n")
        print(f"  {GREEN}1.{RESET} Add Expense")
        print(f"  {GREEN}2.{RESET} View All Expenses")
        print(f"  {GREEN}3.{RESET} Filter Expenses")
        print(f"  {GREEN}4.{RESET} Expense Summary")
        print(f"  {GREEN}5.{RESET} Quit")

        choice = input(f"\n{YELLOW}Choose an option (1-5): {RESET}").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            print(f"\n{GREEN}Your expenses are saved. Goodbye!{RESET}")
            break
        else:
            print(f"\n{RED}Invalid choice. Please enter 1, 2, 3, 4, or 5.{RESET}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram closed. Your previously saved expenses remain in the CSV file.")
