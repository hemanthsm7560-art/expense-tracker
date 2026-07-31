# 💰 Expense Tracker

A command-line Expense Tracker built in Python. Add, view, search, total, and delete personal expenses — with data automatically saved between sessions.

## Features

- **Add Expense** — Record an expense with a title, amount, and category
- **View Expenses** — List all recorded expenses
- **Search by Category** — Filter expenses by category and see the category total
- **Total Expense** — View the total of all recorded expenses
- **Delete Expense** — Remove an expense from the tracker
- **Persistent Storage** — All data is saved to `expenses.txt`, so records aren't lost when you close the program

## Tech Stack

- Python 3
- File handling (plain text, CSV-style storage)
- Object-Oriented Programming (`Expense` class)
- Modular design split across three files

## Project Structure

```
expense-tracker/
├── expense_tracker.py   # Main application / menu logic
├── expense.py            # Expense class definition
├── file_handler.py        # Load/save logic for expenses.txt
├── expenses.txt           # Auto-generated data file (created on first run)
└── README.md
```

## How to Run

```bash
python expense_tracker.py
```

You'll see a menu-driven interface:

```
===== EXPENSE TRACKER =====

1. Add Expense
2. View Expenses
3. Search by Category
4. Total Expense
5. Delete Expense
6. Exit
Enter your choice:
```

## What I Learned

- Splitting a project across multiple files/modules for cleaner organization
- Reading and writing structured data to a text file for persistence
- Input validation to prevent the program from crashing on bad input
- Using list comprehensions to filter and sum data (e.g. category totals)

## Possible Future Improvements

- Switch storage from plain text to JSON or SQLite for more robust data handling
- Add date tracking for each expense (e.g. monthly summaries)
- Add editing of existing expenses, not just delete
- Visualize spending by category using Matplotlib

---
*Built as part of my Python learning journey.*
