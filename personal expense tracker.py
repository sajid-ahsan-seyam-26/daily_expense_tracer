import csv
import os

FILE_NAME = "expenses.csv"


def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Type", "Amount", "Category", "Date"])


def add_transaction():
    print("\n--- Add Transaction ---")
    trans_type = input("Enter type (income/expense): ").lower()

    if trans_type not in ["income", "expense"]:
        print("Invalid type. Please enter income or expense.")
        return

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount.")
        return

    category = input("Enter category (example: food, salary, transport): ")
    date = input("Enter date (YYYY-MM-DD): ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([trans_type, amount, category, date])

    print("Transaction added successfully.")


def view_transactions():
    print("\n--- All Transactions ---")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        rows = list(reader)

        if len(rows) <= 1:
            print("No transactions found.")
            return

        for row in rows:
            print(row)


def calculate_summary():
    total_income = 0
    total_expense = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            amount = float(row["Amount"])

            if row["Type"] == "income":
                total_income += amount
            elif row["Type"] == "expense":
                total_expense += amount

    balance = total_income - total_expense

    print("\n--- Summary ---")
    print("Total Income :", total_income)
    print("Total Expense:", total_expense)
    print("Balance      :", balance)


def monthly_summary():
    print("\n--- Monthly Summary ---")
    month = input("Enter month (YYYY-MM): ")

    income = 0
    expense = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Date"].startswith(month):
                amount = float(row["Amount"])

                if row["Type"] == "income":
                    income += amount
                elif row["Type"] == "expense":
                    expense += amount

    print(f"\nSummary for {month}")
    print("Total Income :", income)
    print("Total Expense:", expense)
    print("Balance      :", income - expense)


def main():
    create_file()

    while True:
        print("\n===== Personal Expense Tracker =====")
        print("1. Add Transaction")
        print("2. View All Transactions")
        print("3. View Total Summary")
        print("4. View Monthly Summary")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_transaction()
        elif choice == "2":
            view_transactions()
        elif choice == "3":
            calculate_summary()
        elif choice == "4":
            monthly_summary()
        elif choice == "5":
            print("Thank you for using Expense Tracker.")
            break
        else:
            print("Invalid choice. Please try again.")


main()