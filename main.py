class Transaction:
    def __init__(self, date, description, category, amount):
        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self):
        return f"{self.date},{self.description},{self.category},{self.amount}"
class BudgetTracker:
    def __init__(self):
        self.transactions = []
        self.budget_limits = {}

    def load_transactions(self, filename):
        with open(filename, "r") as file:
            for line in file:
                date, description, category, amount = line.strip().split(",")
                transaction = Transaction(date, description, category, float(amount))
                self.transactions.append(transaction)

    def view_transactions(self):
        for transaction in self.transactions:
            print(transaction.to_line())
tracker = BudgetTracker()
tracker.load_transactions("transactions.txt")
tracker.view_transactions()
