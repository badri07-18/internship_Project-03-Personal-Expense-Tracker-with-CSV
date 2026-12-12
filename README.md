# InternCircle Project 03 — Personal Expense Tracker with CSV

A menu-driven Python program to add, view, filter, and summarize personal expenses. Records are stored persistently in `expenses.csv`.

## Requirements
- Python 3.10 or newer
- VS Code, IDLE, or another Python editor
- No third-party packages required (`csv` and `datetime` are built into Python)

## Project files
- `main.py` — application source code
- `expenses.csv` — example data with 10 made-up expenses across October and November 2026
- `README.md` — this guide

## Run the program
1. Extract the ZIP file.
2. Open the extracted `InternCircle_Project_03` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Run:

   ```bash
   python main.py
   ```

   On Windows, if needed, use `py main.py`. On macOS/Linux, use `python3 main.py`.

## Menu
1. Add Expense
2. View All Expenses
3. Filter Expenses (by category or month)
4. Expense Summary (category totals, grand total, biggest expense)
5. Quit

## Data format
The CSV file uses these columns:

```csv
date,category,description,amount
2026-10-02,Food,Breakfast,85.00
```

Dates must use `YYYY-MM-DD`. Amounts must be valid positive numbers. If `expenses.csv` is missing, the program creates it with the required header. New records are appended and remain available after restarting the program.

## Test persistence
The included CSV has 10 fictional sample records across two months. Run the program, view the records, quit, start it again, and confirm the records remain. You can add more test records using the menu.

## Note about sample data
All included expenses are fictional examples. Do not add bank account numbers, card details, or other sensitive financial information to a public repository.
