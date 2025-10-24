import sqlite3
from datetime import date

#Connect to SQLite
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

#Create table if it doesn't exists
cursor.execute('''CREATE TABLE IF NOT EXISTS expenses(
               id PRIMARY KEY AUTOINCREMENT,
               date TEXT,
               category TEXT,
               amount REAL,
               description TEXT)''')

conn.commit()

def add_expense():
    category = input("Enter category (food/Travel/Shopping/etc): ")
    amount = input("Enter the amount: ")
    description = input("Enter description: ")
    today = date.today().strftime("%d-%m-%Y")

    cursor.execute("INSERT INTO expenses (date, category, amount, description), VALUES(?,?,?,?)",
                   (today, category, amount, description))
    conn.commit()
    print("Expense added Succesfully!\n")


