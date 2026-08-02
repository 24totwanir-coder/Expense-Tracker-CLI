Expense Tracker CLI
Overview
Expense Tracker CLI is a Python-based command-line application that helps users manage their personal income and expenses. The application allows users to add transactions, view records, generate monthly summaries, export reports in CSV and Excel formats, and create expense distribution charts.

Features
Add income records
Add expense records
View all transactions
Generate monthly summaries
Export reports to CSV
Export reports to Excel
Generate expense distribution pie charts
Input validation for dates and amounts
Store data using CSV files
Technologies Used
Python 3
Pandas
Matplotlib
CSV
Datetime
OpenPyXL
Project Structure
Expense_Tracker_CLI/
│
├── main.py
├── expense_tracker.py
├── storage.py
├── reports.py
├── charts.py
├── expenses.csv
├── requirements.txt
├── README.md
│
└── exports/
Installation
Clone the repository:

git clone https://github.com/your-github-username/expense-tracker-cli.git
Navigate to the project directory:

cd expense-tracker-cli
Install the required dependencies:

pip install -r requirements.txt
Running the Application
python main.py
Application Menu
=============================================
        EXPENSE TRACKER CLI
=============================================
1. Add Income
2. Add Expense
3. View All Records
4. Monthly Summary
5. Export Report
6. Export Chart
7. Exit
=============================================
Project Modules
main.py – Handles the menu and user interaction.
expense_tracker.py – Manages income, expense, and record viewing operations.
storage.py – Handles reading from and writing to the CSV file.
reports.py – Generates monthly summaries and exports reports.
charts.py – Creates and saves expense distribution charts.
Sample Monthly Summary
========== Monthly Summary ==========

Month         : 2026-07
Total Income  : ₹50000.00
Total Expense : ₹3500.00
Savings       : ₹46500.00
Outputs
The application generates the following files:

Monthly Report (.csv)
Monthly Report (.xlsx)
Expense Distribution Chart (.png)
Future Enhancements
Edit existing records
Delete records
Search transactions
SQLite database support
Budget planning
User authentication
Interactive dashboard
Author
Ritesh Totwani

Developed as part of a Python Internship Project.