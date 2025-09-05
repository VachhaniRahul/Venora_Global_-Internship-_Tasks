import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


def init_file():
    """Create CSV file with headers if it doesn't exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])


def add_expense():
    """Add a new expense entry."""
    date = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")

    category = input("Enter category (Food, Travel, Shopping, etc.): ").strip()
    try:
        amount = float(input("Enter amount: ").strip())
    except ValueError:
        print("❌ Invalid amount. Try again.")
        return
    description = input("Enter description: ").strip()

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("✅ Expense added successfully!")


def view_expenses():
    """View all expenses."""
    if not os.path.exists(FILE_NAME):
        print("⚠ No expenses found.")
        return

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        expenses = list(reader)

    if len(expenses) <= 1:
        print("⚠ No expenses recorded yet.")
        return

    print("\n=== All Expenses ===")
    for row in expenses:
        print(" | ".join(row))


def summary():
    """Show total and category-wise spending."""
    if not os.path.exists(FILE_NAME):
        print("⚠ No expenses found.")
        return

    total = 0
    category_totals = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            amount = float(row["Amount"])
            total += amount
            category = row["Category"]
            category_totals[category] = category_totals.get(category, 0) + amount

    print("\n=== Expense Summary ===")
    print(f"Total Spent: ₹{total:.2f}")
    print("By Category:")
    for cat, amt in category_totals.items():
        print(f" - {cat}: ₹{amt:.2f}")


def main():
    init_file()
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Summary")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summary()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
