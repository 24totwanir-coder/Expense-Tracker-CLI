from storage import load_records
import pandas as pd
import os
from storage import load_records

def monthly_summary():

    records = load_records()

    month = input("Enter Month (YYYY-MM): ")

    total_income = 0
    total_expense = 0

    for row in records:

        date = row[0]
        record_type = row[1]
        amount = float(row[3])

        # Check if the record belongs to the entered month
        if date.startswith(month):

            if record_type == "Income":
                total_income += amount

            elif record_type == "Expense":
                total_expense += amount

    savings = total_income - total_expense

    print("\n========== Monthly Summary ==========\n")
    print(f"Month         : {month}")
    print(f"Total Income  : ₹{total_income:.2f}")
    print(f"Total Expense : ₹{total_expense:.2f}")
    print(f"Savings       : ₹{savings:.2f}")



def export_report():

    records = load_records()

    month = input("Enter Month (YYYY-MM): ")

    filtered_records = []

    for row in records:

        if row[0].startswith(month):
            filtered_records.append(row)

    if len(filtered_records) == 0:
        print("\nNo records found for this month.")
        return

    df = pd.DataFrame(
        filtered_records,
        columns=["Date", "Type", "Category", "Amount"]
    )

    os.makedirs("exports", exist_ok=True)

    csv_file = f"exports/{month}_report.csv"
    excel_file = f"exports/{month}_report.xlsx"

    df.to_csv(csv_file, index=False)
    df.to_excel(excel_file, index=False)

    print("\nReport exported successfully!")
    print("CSV   :", csv_file)
    print("Excel :", excel_file)