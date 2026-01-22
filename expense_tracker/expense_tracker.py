import csv
import os
from datetime import datetime
from collections import defaultdict
import matplotlib.pyplot as plt

DATA_FILE = "expenses.csv"
CHART_DIR = "charts"

if not os.path.exists(CHART_DIR):
    os.makedirs(CHART_DIR)

# Initialize CSV file
def init_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "category", "amount", "type"])

# Add income or expense
def add_entry():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    entry_type = input("Type (income/expense): ").lower()

    with open(DATA_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, entry_type])

    print("Entry added successfully ✅")

# Monthly summary
def monthly_summary():
    month = input("Enter month (YYYY-MM): ")

    income = 0
    expense = 0
    category_totals = defaultdict(float)

    with open(DATA_FILE, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["date"].startswith(month):
                amt = float(row["amount"])
                if row["type"] == "income":
                    income += amt
                else:
                    expense += amt
                    category_totals[row["category"]] += amt

    print("\n--- Monthly Summary ---")
    print(f"Total Income : ₹{income}")
    print(f"Total Expense: ₹{expense}")
    print(f"Balance      : ₹{income - expense}")

    if category_totals:
        generate_chart(month, category_totals)

# Generate expense chart
def generate_chart(month, data):
    categories = list(data.keys())
    amounts = list(data.values())

    plt.figure()
    plt.bar(categories, amounts)
    plt.title(f"Expenses for {month}")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.tight_layout()

    file_path = f"{CHART_DIR}/expense_{month}.png"
    plt.savefig(file_path)
    plt.close()

    print(f"Expense chart saved as {file_path} 📊")

# Export to CSV
def export_csv():
    export_file = input("Enter export file name (e.g. report.csv): ")
    with open(DATA_FILE, "r") as src, open(export_file, "w", newline="") as dest:
        dest.write(src.read())
    print("Data exported successfully 📁")

# Main menu
def menu():
    init_file()
    while True:
        print("\nExpense Tracker CLI")
        print("1. Add Income/Expense")
        print("2. Monthly Summary")
        print("3. Export to CSV")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_entry()
        elif choice == "2":
            monthly_summary()
        elif choice == "3":
            export_csv()
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid option ❌")

if __name__ == "__main__":
    menu()
