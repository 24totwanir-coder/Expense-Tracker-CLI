import matplotlib.pyplot as plt
from storage import load_records


def export_chart():

    records = load_records()

    month = input("Enter Month (YYYY-MM): ")

    categories = {}

    for row in records:

        date = row[0]
        record_type = row[1]
        category = row[2]
        amount = float(row[3])

        if date.startswith(month) and record_type == "Expense":

            if category in categories:
                categories[category] += amount
            else:
                categories[category] = amount

    if len(categories) == 0:
        print("\nNo expense records found for this month.")
        return

    plt.figure(figsize=(7,7))

    plt.pie(
        categories.values(),
        labels=categories.keys(),
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title(f"Expense Distribution - {month}")

    plt.savefig(f"exports/{month}_expense_chart.png")

    plt.close()

    print("\nChart exported successfully!")
    print(f"Saved as exports/{month}_expense_chart.png")