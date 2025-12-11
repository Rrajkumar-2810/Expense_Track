import sqlite3
from tkinter import *
from tkinter import ttk, messagebox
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
#Functions

def add_expense():
    category = category_entry.get()
    amount = amount_entry.get()
    description = desc_entry.get()
    today = date.today().strftime("%d-%m-%Y") #Gets today's date and formats it into a string

    if category == "" or amount == "":
        messagebox.showwarning("Input Error", "Please input all fields!")
        return
    
    try:
        cursor.execute("INSERT INTO expenses (date, category, amount, description), VALUES(?,?,?,?)",
                   (today, category, amount, description))
        conn.commit()
        category
        messagebox.showinfo("Success", "Expense added")
        show_expenses()
        category_entry.delete(0, END)
        amount_entry.delete(0,END)
        desc_entry.delete(0,END)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def show_expenses():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", END, values=row)

def delete_expenses():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Select a record to delete")
        return
    item = tree.item(selected[0])  
    expense_id = item['values'][0]
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    messagebox.showinfo("Deleted", "Expense removed succesfully")
    show_expenses()

'''
def view_summary():
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    rows = cursor.fetchall()
    total = sum([r[1] for r in rows])
    print("\n--- Expense Summary ---")
    for row in rows:
        print("f{row[0]} = ₹{row[1]}")
        print(f"Total Spent: ₹{total}\n")


if __name__ == "_main_":
    main()
    conn.close()
'''

#UI
root = Tk()
root.title("Expense Tracker")
root.geometry("700x300")
root.config(bg="#f2f2f2")

#Input Frame
input_frame = Frame(root, bg="#f2f2f2")
input_frame.pack(pady=10)

Label(input_frame, text="Category:", bg="#f2f2f2").grid(row=0, column=0, padx=5, pady=5)
category_entry = Entry(input_frame, width=20)
category_entry.grid(row=0, column=1, padx=5)

Label(input_frame, text="Amount:", bg="#f2f2f2").grid(row=0, column=2, padx=5, pady=5)
amount_entry = Entry(input_frame, width=20)
amount_entry.grid(row=0, column=3, padx=5)

Label(input_frame, text="Description", bg="#f2f2f2").grid(row=1, column=0, padx=5, pady=5)
desc_entry = Entry(input_frame, width=50)
desc_entry.grid(row=1, column=1, columnspan=3, padx=5)

Button(input_frame, text="Add Expense", command=add_expense, bg="#4CAF50", fg="white").grid(row=2, column=0, columnspan=4, pady=10)

#Treeview (Table)
tree_frame = Frame(root)
tree_frame.pack(pady=10)

columns = ("ID", "Date", "Category", "Amount", "Description")
tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=10)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)

tree.pack()

#Delete Button
Button(root, text="Delete Selected", command=delete_expenses, bg="#f44336", fg="white").pack(pady=10)

#Show data on startup
show_expenses()

root.mainloop()
conn.close()
