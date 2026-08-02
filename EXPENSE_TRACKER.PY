from storage import save_record, load_records
from datetime import datetime


def add_income():
    print("\n----- Add Income -----")

    # Validate Date
    while True:
        date = input("Enter Date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")

    # Validate Category
    while True:
        category = input("Enter Category: ").strip()

        if category:
            break
        else:
            print("Category cannot be empty!")

    # Validate Amount
    while True:
        try:
            amount = float(input("Enter Amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    save_record(date, "Income", category, amount)

    print("\n✅ Income added successfully!")


def add_expense():
    print("\n----- Add Expense -----")

    # Validate Date
    while True:
        date = input("Enter Date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date! Please use YYYY-MM-DD.")

    # Validate Category
    while True:
        category = input("Enter Category: ").strip()

        if category:
            break
        else:
            print("Category cannot be empty!")

    # Validate Amount
    while True:
        try:
            amount = float(input("Enter Amount: "))

            if amount <= 0:
                print("Amount must be greater than zero.")
            else:
                break

        except ValueError:
            print("Please enter a valid number.")

    save_record(date, "Expense", category, amount)

    print("\n✅ Expense added successfully!")


def view_records():

    records = load_records()

    if len(records) == 0:
        print("\nNo records found.")
        return

    print("\n========== All Records ==========\n")

    print("{:<12} {:<10} {:<20} {:>10}".format(
        "Date", "Type", "Category", "Amount"))

    print("-" * 60)

    for row in records:
        print("{:<12} {:<10} {:<20} {:>10}".format(
            row[0], row[1], row[2], row[3]))