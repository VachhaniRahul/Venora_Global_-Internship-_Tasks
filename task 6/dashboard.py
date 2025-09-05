import matplotlib.pyplot as plt
import csv
import os

FILE_NAME = "sales_data.csv"


def init_file():
    """Create a sample CSV file if it doesn't exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Month", "Sales", "Profit"])
            writer.writerows([
                ["January", 12000, 4000],
                ["February", 15000, 5000],
                ["March", 18000, 6000],
                ["April", 10000, 2000],
                ["May", 22000, 7000],
                ["June", 25000, 9000]
            ])


def load_data():
    """Load sales data from CSV file."""
    months, sales, profits = [], [], []
    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            months.append(row["Month"])
            sales.append(int(row["Sales"]))
            profits.append(int(row["Profit"]))
    return months, sales, profits


def plot_sales(months, sales):
    plt.figure(figsize=(8, 5))
    plt.plot(months, sales, marker="o", label="Sales", color="blue")
    plt.title("Monthly Sales")
    plt.xlabel("Month")
    plt.ylabel("Sales Amount")
    plt.legend()
    plt.grid(True)
    plt.show()


def plot_profit(months, profits):
    plt.figure(figsize=(8, 5))
    plt.bar(months, profits, color="green")
    plt.title("Monthly Profit")
    plt.xlabel("Month")
    plt.ylabel("Profit Amount")
    plt.show()


def plot_sales_vs_profit(months, sales, profits):
    plt.figure(figsize=(8, 5))
    plt.bar(months, sales, alpha=0.6, label="Sales")
    plt.bar(months, profits, alpha=0.6, label="Profit")
    plt.title("Sales vs Profit")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.legend()
    plt.show()


def main():
    init_file()
    months, sales, profits = load_data()

    while True:
        print("\n=== Data Visualization Dashboard ===")
        print("1. Line Chart - Sales")
        print("2. Bar Chart - Profit")
        print("3. Compare Sales vs Profit")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            plot_sales(months, sales)
        elif choice == "2":
            plot_profit(months, profits)
        elif choice == "3":
            plot_sales_vs_profit(months, sales, profits)
        elif choice == "4":
            print("👋 Exiting Dashboard...")
            break
        else:
            print("❌ Invalid choice, try again.")


if __name__ == "__main__":
    main()
