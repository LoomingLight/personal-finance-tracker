class Expense:

    def __init__(self, name, category, amount) -> None:
        self.amount = amount
        self.category = category
        self.name = name

    def __repr__(self):
        return f"{self.name} ({self.category}): ₱{self.amount:.2f}"
