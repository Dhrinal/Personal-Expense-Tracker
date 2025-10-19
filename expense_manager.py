import csv
import matplotlib.pyplot as plt
from database import insert_expense, fetch_expenses, delete_expense

def add_expense(date, category, description, amount):
    insert_expense(date, category, description, amount)

def get_expenses():
    return fetch_expenses()

def remove_expense(expense_id):
    delete_expense(expense_id)

def export_expenses(filename="expenses_report.csv"):
    data = fetch_expenses()
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Date", "Category", "Description", "Amount"])
        writer.writerows(data)
    return filename

def show_category_chart():
    data = fetch_expenses()
    if not data:
        print("No data found!")
        return
    categories = {}
    for _, _, category, _, amount in data:
        categories[category] = categories.get(category, 0) + amount

    plt.figure(figsize=(6, 6))
    plt.pie(categories.values(), labels=categories.keys(), autopct="%1.1f%%", startangle=140)
    plt.title("Expense Distribution by Category")
    plt.show()
