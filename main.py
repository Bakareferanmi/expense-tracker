import json
import os

FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_expenses(expenses):
    with open(FILE, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    title = input("Expense name: ")
    amount = float(input("Amount: "))

    expenses.append({
        "title": title,
        "amount": amount
    })

    save_expenses(expenses)

    print("Expense added successfully.\n")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return

    print("\nExpenses")
    print("-" * 30)

    for index, expense in enumerate(expenses, start=1):
        print(f"{index}. {expense['title']} - ₦{expense['amount']}")

    print()


def total_expense(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\nTotal Spent: ₦{total}\n")


def menu():
    expenses = load_expenses()

    while True:
        print("Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expense(expenses)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    menu()
