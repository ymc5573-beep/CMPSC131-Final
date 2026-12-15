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
    
    def add_transaction(self):
        date = input("Enter date (MM/DD/YYYY): ")
        description = input("Enter description: ")
        category = input("Enter category: ")

        while True:
            try:
                amount = float(input("Enter amount: "))
                break
            except ValueError:
                print("Please enter a number.")

        self.transactions.append(
            Transaction(date, description, category, amount)
        )
        print("Transaction added.")

    def category_totals(self):
        totals = {}

        for transaction in self.transactions:
            if transaction.amount < 0:
                category = transaction.category
                if category not in totals:
                    totals[category] = 0
                totals[category] += abs(transaction.amount)

        return totals

    def set_budget(self):
        category = input("Enter category: ")

        while True:
            try:
                limit = float(input("Enter budget limit: "))
                if limit >= 0:
                    break
                print("Enter a positive or zero amount.")
            except ValueError:
                print("Please enter a number.")

        self.budget_limits[category] = limit
        print("Budget saved.")
    def monthly_matrix(self):
        categories = sorted(set(t.category for t in self.transactions))
        matrix = []

        for category in categories:
            matrix.append([0] * 12)

        for transaction in self.transactions:
            if transaction.amount < 0:
                row = categories.index(transaction.category)
                month = int(transaction.date[:2]) - 1
                matrix[row][month] += abs(transaction.amount)

        return categories, matrix

    def show_matrix(self):
        categories, matrix = self.monthly_matrix()

        print("Category".ljust(16), end="")
        for month in range(1, 13):
            print(f"{month:>8}", end="")
        print()

        for i in range(len(categories)):
            print(categories[i].ljust(16), end="")
            for amount in matrix[i]:
                print(f"{amount:>8.2f}", end="")
            print()

    def is_over_budget(self, category, amount):
        if category in self.budget_limits:
            return amount > self.budget_limits[category]
        return False

    def category_summary(self):
        totals = self.category_totals()
        categories, matrix = self.monthly_matrix()

        for category in totals:
            print(f"{category}: ${totals[category]:.2f}")

            row = categories.index(category)

            for month in range(12):
                if self.is_over_budget(category, matrix[row][month]):
                    print(f"Month {month + 1}: *** OVER BUDGET ***")
    def find_refund_matches(self):
        transactions = sorted(self.transactions, key=lambda t: t.amount)

        left = 0
        right = len(transactions) - 1
        found = False

        while left < right:
            total = transactions[left].amount + transactions[right].amount

            if abs(total) < 0.01:
                if transactions[left].amount < 0 and transactions[right].amount > 0:
                    print("Possible refund match:")
                    print(transactions[left].to_line())
                    print(transactions[right].to_line())
                    found = True

                left += 1
                right -= 1

            elif total < 0:
                left += 1

            else:
                right -= 1

        if not found:
            print("No refund matches found.")

    def date_key(self, date):
        month, day, year = date.split("/")
        return year + month + day

    def binary_search(self, transactions, target, left, right):
        if left > right:
            return []

        middle = (left + right) // 2
        current = self.date_key(transactions[middle].date)

        if current == target:
            return (
                self.binary_search(transactions, target, left, middle - 1)
                + [transactions[middle]]
                + self.binary_search(transactions, target, middle + 1, right)
            )

        elif current < target:
            return self.binary_search(
                transactions, target, middle + 1, right
            )

        else:
            return self.binary_search(
                transactions, target, left, middle - 1
            )

    def find_transaction_by_date(self):
        date = input("Enter date (MM/DD/YYYY): ")
        transactions = sorted(
            self.transactions, key=lambda t: self.date_key(t.date)
        )

        results = self.binary_search(
            transactions, self.date_key(date), 0, len(transactions) - 1
        )

        if results:
            for transaction in results:
                print(transaction.to_line())
        else:
            print("No transactions found.")
    def save_session(self):
        with open("session.txt", "w") as file:
            for transaction in self.transactions:
                file.write("T," + transaction.to_line() + "\n")

            for category in self.budget_limits:
                limit = self.budget_limits[category]
                file.write(f"B,{category},{limit}\n")

        print("Session saved.")

    def load_session(self):
        try:
            with open("session.txt", "r") as file:
                self.transactions = []
                self.budget_limits = {}

                for line in file:
                    parts = line.strip().split(",")

                    if parts[0] == "T":
                        transaction = Transaction(
                            parts[1], parts[2], parts[3], float(parts[4])
                        )
                        self.transactions.append(transaction)

                    elif parts[0] == "B":
                        self.budget_limits[parts[1]] = float(parts[2])

            print("Session loaded.")

        except FileNotFoundError:
            print("No saved session found.")

    def export_report(self):
        totals = self.category_totals()
        categories, matrix = self.monthly_matrix()

        with open("report.txt", "w") as file:
            file.write("FinTrack Financial Report\n\n")
            file.write("Category Summary\n")

            for category in totals:
                file.write(f"{category}: ${totals[category]:.2f}\n")

                row = categories.index(category)

                for month in range(12):
                    if self.is_over_budget(category, matrix[row][month]):
                        file.write(f"Month {month + 1}: OVER BUDGET\n")

            file.write("\nMonthly Spending Matrix\n")
            file.write("Category".ljust(16))

            for month in range(1, 13):
                file.write(f"{month:>8}")

            file.write("\n")

            for i in range(len(categories)):
                file.write(categories[i].ljust(16))

                for amount in matrix[i]:
                    file.write(f"{amount:>8.2f}")

                file.write("\n")

        print("Report exported to report.txt.")
def main():
    tracker = BudgetTracker()

    while True:
        print("\n===== FinTrack =====")
        print("1. Load transactions")
        print("2. View transactions")
        print("3. Add transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set budget limit")
        print("7. Find refund matches")
        print("8. Search by date")
        print("9. Export report")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                tracker.load_transactions("transactions.txt")
                print("Transactions loaded.")
            except FileNotFoundError:
                print("File not found.")

        elif choice == "2":
            tracker.view_transactions()

        elif choice == "3":
            tracker.add_transaction()

        elif choice == "4":
            tracker.category_summary()

        elif choice == "5":
            tracker.show_matrix()

        elif choice == "6":
            tracker.set_budget()

        elif choice == "7":
            tracker.find_refund_matches()

        elif choice == "8":
            tracker.find_transaction_by_date()

        elif choice == "9":
            tracker.export_report()

        elif choice == "10":
            tracker.save_session()

        elif choice == "11":
            tracker.load_session()

        elif choice == "12":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


main()