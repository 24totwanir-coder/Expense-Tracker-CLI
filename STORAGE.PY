import csv

FILE_NAME = "expenses.csv"


def save_record(date, record_type, category, amount):
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, record_type, category, amount])

def load_records():
    records = []

    try:
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)

            next(reader)

            for row in reader:
                records.append(row)

    except FileNotFoundError:
        pass

    return records