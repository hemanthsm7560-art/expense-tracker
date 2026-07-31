"""
Expense Tracker
A simple command-line app to track personal expenses:
add, view, search by category, total, and delete.

Data is saved to expenses.txt so your records persist between runs.
"""

from expense import Expense
from file_handler import load_expenses, save_expenses

expenses = load_expenses()


def get_amount_input():
    """Prompt for an expense amount and validate it's a number."""
    try:
        amount = float(input("Enter Expense amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return None
        return amount
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return None


def add_expense():
    title = input("Enter expense title: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    amount = get_amount_input()
    if amount is None:
        return

    category = input("Enter Expense Category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    expense = Expense(title, amount, category)
    expenses.append(expense)
    save_expenses(expenses)
    print("\nExpense Added Successfully!\n")


def view_expenses():
    if len(expenses) == 0:
        print("\nNo expenses found!\n")
        return
    print("\n------ All Expenses ------")
    for i, expense in enumerate(expenses, start=1):
        expense.display(i)


def search_by_category():
    if len(expenses) == 0:
        print("\nNo expenses found!\n")
        return

    category = input("Enter category to search: ").strip().lower()
    matches = [e for e in expenses if e.category.lower() == category]

    if not matches:
        print(f"\nNo expenses found in category '{category}'.\n")
        return

    print(f"\n------ Expenses in '{category}' ------")
    for i, expense in enumerate(matches, start=1):
        expense.display(i)

    total = sum(e.amount for e in matches)
    print(f"\nTotal for '{category}': ₹{total:.2f}")


def total_expense():
    if len(expenses) == 0:
        print("\nNo expenses found!\n")
        return
    total = sum(e.amount for e in expenses)
    print(f"\nTotal Expenses: ₹{total:.2f}\n")


def delete_expense():
    if len(expenses) == 0:
        print("\nNo expenses found!\n")
        return

    view_expenses()
    try:
        choice = int(input("\nEnter the number of the expense to delete: "))
        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)
            print(f"\nDeleted: {removed.title} (₹{removed.amount:.2f})\n")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid Input!")


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====\n")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search by Category")
        print("4. Total Expense")
        print("5. Delete Expense")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_by_category()
        elif choice == "4":
            total_expense()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()
