class Expense:
    """Represents a single expense with a title, amount, and category."""

    def __init__(self, title, amount, category):
        self.title = title
        self.amount = amount
        self.category = category

    def __str__(self):
        """Used when saving to file (CSV-style format)."""
        return f"{self.title},{self.amount},{self.category}"

    def display(self, index=None):
        """Nicely formatted print for viewing in the console."""
        prefix = f"{index}. " if index is not None else ""
        print(f"{prefix}{self.title} | ₹{self.amount:.2f} | {self.category}")
