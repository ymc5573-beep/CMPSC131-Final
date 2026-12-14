class Transaction:
    def __init__(self, date, description, category, amount):
        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self):
        return f"{self.date},{self.description},{self.category},{self.amount}"
