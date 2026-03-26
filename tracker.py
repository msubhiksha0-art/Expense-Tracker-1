import json
import os
from datetime import datetime
from collections import defaultdict
import matplotlib.pyplot as plt

DATA_FILE = "expenses.json"

# ---------------- LOAD & SAVE ----------------

def load_expenses():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)

# ---------------- ADD EXPENSE ----------------

def add_expense(expenses):
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food, Travel, etc): ")
    note = input("Enter note: ")
    date = datetime.now().strftime("%Y-%m-%d")

    expenses.append({
        "amount": amount,
        "category": category,
        "note": note,
        "date": date
    })

    save_expenses(expenses)
    print("✅ Expense added successfully!\n")

# ---------------- VIEW EXPENSES ----------------

def view_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return

    print("\n--- All Expenses ---")
    for exp in expenses:
        print(f"{exp['date']} | ₹{exp['amount']} | {exp['category']} | {exp['note']}")
    print()

# ---------------- CATEGORY SUMMARY ----------------

def category_summary(expenses):
    summary = defaultdict(float)

    for exp in expenses:
        summary[exp['category']] += exp['amount']

    print("\n--- Category Summary ---")
    for cat, amt in summary.items():
        print(f"{cat}: ₹{amt}")
    print()

    return summary

# ---------------- MONTHLY SUMMARY ----------------

def monthly_summary(expenses):
    summary = defaultdict(float)

    for exp in expenses:
        month = exp['date'][:7]
        summary[month] += exp['amount']

    print("\n--- Monthly Summary ---")
    for m, amt in summary.items():
        print(f"{m}: ₹{amt}")
    print()

    return summary

# ---------------- GRAPH DASHBOARD ----------------

def show_dashboard(expenses):
    if not expenses:
        print("No data to show.\n")
        return

    cat_summary = category_summary(expenses)
    month_summary = monthly_summary(expenses)

    # ---- Category Bar Graph ----
    plt.figure()
    plt.bar(cat_summary.keys(), cat_summary.values())
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.show()

    # ---- Category Pie Chart ----
    plt.figure()
    plt.pie(cat_summary.values(), labels=cat_summary.keys(), autopct='%1.1f%%')
    plt.title("Category Distribution")
    plt.show()


  
# ---------------- MAIN MENU ----------------

def main():
    expenses = load_expenses()

    while True:
        print("====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Category Summary")
        print("4. Monthly Summary")
        print("5. Show Dashboard (Graphs)")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            category_summary(expenses)
        elif choice == '4':
            monthly_summary(expenses)
        elif choice == '5':
            show_dashboard(expenses)
        elif choice == '6':
            print("Exiting...")
            break
        else:
            print("Invalid choice!\n")

# Run the program
main()