import json
from datetime import date
import math
from json import JSONDecodeError

FILE_NAME = "expenses.json"

def load_expenses():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            expenses = json.load(file)
            if not isinstance(expenses, list):
                raise ValueError("Expected a list of expenses.")
            return expenses
    except FileNotFoundError:
        return []
    except JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {FILE_NAME}: {e}") from e


def store_expenses(expenses):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)

def get_valid_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))
            if not math.isfinite(amount) or amount <= 0:
                print("Amount must be a finite number greater than 0.")
                continue
                
            return amount
        except ValueError:
            print(f"Invalid amount. Please enter a number.")


def get_valid_text(prompt):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("Input cannot be empty.")
            continue
        return user_input
        


def add_expense(expenses):
    description = get_valid_text("Enter expense description: ")
    category = get_valid_text("Enter category: ").lower()
    amount = get_valid_amount()
    new_id = max((expense["id"] for expense in expenses), default=0) + 1

    today = date.today().isoformat()

    expenses.append(
        {
        "id": new_id,
        "description": description,
        "category": category,
        "amount": amount,
        "date": today
        }
    )
    store_expenses(expenses)

    print("Expense added successfully!")


def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return 
    
    print("========== EXPENSES ==========")
    for expense in expenses:
        print(f"ID: {expense["id"]}")
        print(f"Description: {expense["description"]}")
        print(f"Category: {expense["category"]}")
        print(f"Amount: ₹{expense["amount"]:.2f}")
        print(f"Date: {expense["date"]}")
        print("------------------------------")


def calculate_total_amount(expenses):
    return sum(expense["amount"] for expense in expenses)


def calculate_total_by_category(expenses):
    category_total = {}
    for expense in expenses:
        category = expense["category"].strip().lower()
        category_total[category] = category_total.get(category, 0) + expense["amount"]

    return category_total


def main():
    try:
        expenses = load_expenses()
    except ValueError as e:
        print(e)
        return 

    while True:
        print("========== EXPENSE TRACKER ==========")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. View total expenses")
        print("4. View category summary")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            display_expenses(expenses)
        elif choice == "3":
            total = calculate_total_amount(expenses)
            print(f"Total expenses: ₹{total:.2f}")
        elif choice == "4":
            summary = calculate_total_by_category(expenses)

            for category, amount in summary.items():
                print(f"{category.title()}: ₹{amount:.2f}")

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Error: Invalid choice, enter a valid choice!!")

if __name__ == "__main__":
    main()

