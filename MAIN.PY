from expense_tracker import add_income,add_expense,view_records
from reports import monthly_summary,export_report
from charts import export_chart
def menu():
    while True:
        print("\n" + "=" * 45)
        print("        EXPENSE TRACKER CLI")
        print("=" * 45)
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View All Records")
        print("4. Monthly Summary")
        print("5. Export Report")
        print("6. Export Chart")
        print("7. Exit")
        print("=" * 45)
        
        choice = input("Enter your choice: ")

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            view_records()

        elif choice == "4":
            monthly_summary()

        elif choice == "5":
            export_report()

        elif choice == "6":
            export_chart()

        elif choice == "7":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid Choice! Please try again.")


menu()