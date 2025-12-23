class ExpenseTracker:
    def __init__(self, filename="expenses.txt"):
        self.filename = filename

    def add_expense(self):
        try:
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")

            with open(self.filename, "a") as file:
                file.write(f"{amount},{category},{description}\n")

            print("Expense added successfully!")
        except ValueError:
            print("Invalid amount!")

    def view_expenses(self):
        try:
            with open(self.filename, "r") as file:
                expenses = file.readlines()

            if not expenses:
                print("No expenses found.")
                return

            print("\nExpenses:")
            for exp in expenses:
                amount, category, desc = exp.strip().split(",")
                print(f"₹{amount} | {category} | {desc}")
        except FileNotFoundError:
            print("No expense file found.")

    def total_expense(self):
        total = 0
        try:
            with open(self.filename, "r") as file:
                for line in file:
                    amount = float(line.split(",")[0])
                    total += amount
            print(f"Total Expense: ₹{total}")
        except FileNotFoundError:
            print("No expenses recorded yet.")

def main():
    tracker = ExpenseTracker()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Expense")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.total_expense()
        elif choice == "4":
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
