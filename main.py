from storage import load_expenses
from expenses import (
    add_expense,
    view_expenses,
    calculate_total,
    delete_expense,
    edit_expense,
    search_by_category
)

def main():
    expenses = load_expenses()

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total")
        print("4. Delete Expense")
        print("5. Edit Expense")
        print("6. Search by Category")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            calculate_total(expenses)

        elif choice == "4":
            delete_expense(expenses)

        elif choice == "5":
            edit_expense(expenses)

        elif choice == "6":
            search_by_category(expenses)

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()