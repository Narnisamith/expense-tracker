import sqlite3
from datetime import date

def connect():
    conn = sqlite3.connect("expenses.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            category TEXT,
            note TEXT,
            date TEXT
        )
    """)
    return conn

def add_expense(conn, amount, category, note, day):
    conn.execute(
        "INSERT INTO expenses (amount, category, note, date) VALUES (?, ?, ?, ?)",
        (amount, category, note, day)
    )
    conn.commit()

def show_expenses(conn):
    rows = conn.execute(
        "SELECT id, date, category, amount, note FROM expenses ORDER BY date DESC, id DESC"
    ).fetchall()
    if not rows:
        print("No expenses yet.")
        return rows
    print(f"{'ID':<4} {'Date':<12} {'Category':<12} {'Amount':>10}  Note")
    print("-" * 50)
    for expense_id, day, category, amount, note in rows:
        print(f"{expense_id:<4} {day:<12} {category:<12} {amount:>10.2f}  {note}")
    return rows

def delete_expense(conn):
    if not show_expenses(conn):
        return
    try:
        expense_id = int(input("Enter the ID to delete: "))
    except ValueError:
        print("Please enter a valid ID number.")
        return
    cursor = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    if cursor.rowcount == 0:
        print("No expense with that ID.")
    else:
        print("Deleted!")

def show_total(conn):
    total = conn.execute("SELECT SUM(amount) FROM expenses").fetchone()[0]
    print("Total spent:", total or 0)

def show_by_category(conn):
    rows = conn.execute(
        "SELECT category, SUM(amount) FROM expenses GROUP BY category"
    ).fetchall()
    if not rows:
        print("No expenses yet.")
    for category, total in rows:
        print(category, ":", total)

def get_amount():
    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Amount must be more than 0.")
            else:
                return amount
        except ValueError:
            print("Please enter a number, like 250 or 99.5")

def main():
    conn = connect()
    while True:
        print("\n1. Add expense")
        print("2. View all expenses")
        print("3. Show total")
        print("4. Show total by category")
        print("5. Delete an expense")
        print("6. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            amount = get_amount()
            category = input("Category (food, travel, etc.): ").strip().lower()
            note = input("Note: ")
            add_expense(conn, amount, category, note, str(date.today()))
            print("Expense added!")
        elif choice == "2":
            show_expenses(conn)
        elif choice == "3":
            show_total(conn)
        elif choice == "4":
            show_by_category(conn)
        elif choice == "5":
            delete_expense(conn)
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Please choose 1 to 6.")

main()