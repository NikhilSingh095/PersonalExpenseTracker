from datetime import date
from storage import save_expenses


def add_expense(expenses):
    name = input("Enter expense name: ").strip()
    category = input("Enter category: ").strip()

    if not name or not category:
        print("Name and category cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Please enter a valid amount.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "date": date.today().isoformat()
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    for i, expense in enumerate(expenses, start=1):
        print(f"\nExpense {i}")
        print("Name:", expense["name"])
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])
        print("Date:", expense.get("date", "Unknown"))


def calculate_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print("Total expenses:", total)


def delete_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        number = int(input("Enter expense number to delete: "))
    except ValueError:
        print("Enter a valid number.")
        return

    if 1 <= number <= len(expenses):
        expenses.pop(number - 1)
        save_expenses(expenses)
        print("Expense deleted successfully!")
    else:
        print("Invalid expense number.")


def edit_expense(expenses):
    view_expenses(expenses)

    if not expenses:
        return

    try:
        number = int(input("Enter expense number to edit: "))
    except ValueError:
        print("Enter a valid number.")
        return

    if not 1 <= number <= len(expenses):
        print("Invalid expense number.")
        return

    expense = expenses[number - 1]

    name = input("Enter new name: ").strip()
    category = input("Enter new category: ").strip()

    try:
        amount = float(input("Enter new amount: "))
    except ValueError:
        print("Invalid amount.")
        return

    if not name or not category or amount <= 0:
        print("Please enter valid details.")
        return

    expense["name"] = name
    expense["category"] = category
    expense["amount"] = amount

    save_expenses(expenses)
    print("Expense updated successfully!")


def search_by_category(expenses):
    category = input("Enter category to search: ").strip().lower()

    found = False
    total = 0

    for expense in expenses:
        if expense["category"].lower() == category:
            print(
                expense["name"],
                expense["amount"],
                expense["date"] if "date" in expense else "Unknown"
            )
            total += expense["amount"]
            found = True

    if found:
        print("Category total:", total)
    else:
        print("No expenses found in this category.")