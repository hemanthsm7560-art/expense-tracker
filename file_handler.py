from expense import Expense

DATA_FILE = "expenses.txt"


def load_expenses():
    """Load expenses from expenses.txt. Returns an empty list if the file doesn't exist yet."""
    expenses = []
    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) == 3:
                    title, amount_str, category = data
                    try:
                        amount = float(amount_str)
                        expenses.append(Expense(title, amount, category))
                    except ValueError:
                        # Skip corrupted lines instead of crashing
                        continue
    except FileNotFoundError:
        pass
    return expenses


def save_expenses(expenses):
    """Save the current list of expenses to expenses.txt."""
    with open(DATA_FILE, "w") as file:
        for expense in expenses:
            file.write(str(expense) + "\n")
