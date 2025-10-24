import sqlite3
from datetime import date

#Connect to SQLite
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

#Create table if it doesn't exists
cursor.execute('''CREATE TABLE IF NOT EXISTS expenses(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               date TEXT,
               category TEXT,
               amount REAL,
               description TEXT)''')

conn.commit()

def add_expense():
    category = input("Enter category (food/Travel/Shopping/etc): ")
    amount = input("Enter the amount: ")
    description = input("Enter description: ")
    today = date.today().strftime("%d-%m-%Y") #Gets today's date and formats it into a string

    cursor.execute("INSERT INTO expenses (date, category, amount, description), VALUES(?,?,?,?)",
                   (today, category, amount, description))
    conn.commit()
    print("Expense added Succesfully!\n")

def view_expenses():
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    print("\n--- All expenses ---")
    for row in rows:
        print(f"ID: {row[0]} | Date: {row[1]} | Category: {row[2]} | Amount: {row[3]} | Note: {row[4]}")
    print()

def delete_expenses():
    expense_id = input("Enter the expense_id: ")
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    print("Expense Removed.\n")

def view_summary():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()
    total = sum([r[1] for r in rows])
    print("\n--- Expense Summary ---")
    for row in rows:
        print("f{row[0]} = ₹{row[1]}")
        print(f"Total Spent: ₹{total}\n")

def main():
    while True:
        print("--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expense")
        print("3. Delete Expense")
        print("4. View Summary")
        print("5.Exit")

        choice = input("Enter choice: ")
        if choice == '1':
            add_expense
        if choice == '2':
            view_expenses
        if choice == '3':
            delete_expenses
        if choice == '4':
            view_summary
        if choice == '5':
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "_main_":
    main()
    conn.close()
