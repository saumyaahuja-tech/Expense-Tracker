
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os
from datetime import datetime

# Load database credentials
load_dotenv()

# Connect Python to MySQL
def connect_database():
    try:
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            port=int(os.getenv("DB_PORT", 3306))
        )

        print("Database connected successfully!")
        return conn

    except Error as e:
        print("Database connection error:", e)
        return None


# Add a new expense
def add_expense(conn):
    try:
        expense_date = input("Enter date (YYYY-MM-DD): ")
        datetime.strptime(expense_date, "%Y-%m-%d")

        category = input("Enter category: ").strip()
        description = input("Enter description: ").strip()
        amount = float(input("Enter amount: "))

        if not category or amount <= 0:
            print("Category and a positive amount are required.")
            return

        query = """
        INSERT INTO expenses
        (expense_date, category, description, amount)
        VALUES (%s, %s, %s, %s)
        """

        cursor = conn.cursor()
        cursor.execute(
            query,
            (expense_date, category, description, amount)
        )
        conn.commit()
        cursor.close()

        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount. Please try again.")


# View all expenses
def view_expenses(conn):
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses ORDER BY expense_date DESC")
    records = cursor.fetchall()

    if not records:
        print("No expenses found.")
    else:
        print("\n----------- ALL EXPENSES -----------")

        for row in records:
            print(f"\nID: {row[0]}")
            print(f"Date: {row[1]}")
            print(f"Category: {row[2]}")
            print(f"Description: {row[3]}")
            print(f"Amount: Rs. {row[4]}")

    cursor.close()


# Search expenses by category
def search_expense(conn):
    category = input("Enter category: ").strip()

    cursor = conn.cursor()

    query = """
    SELECT * FROM expenses
    WHERE category = %s
    """

    cursor.execute(query, (category,))
    records = cursor.fetchall()

    if not records:
        print("No expenses found in this category.")
    else:
        for row in records:
            print(row)

    cursor.close()


# Update an existing expense
def update_expense(conn):
    try:
        expense_id = int(input("Enter expense ID to update: "))

        cursor = conn.cursor()

        cursor.execute(
            "SELECT id FROM expenses WHERE id = %s",
            (expense_id,)
        )

        if cursor.fetchone() is None:
            print("Expense ID not found.")
            cursor.close()
            return

        category = input("Enter new category: ").strip()
        description = input("Enter new description: ").strip()
        amount = float(input("Enter new amount: "))

        if not category or amount <= 0:
            print("Invalid category or amount.")
            cursor.close()
            return

        query = """
        UPDATE expenses
        SET category = %s,
            description = %s,
            amount = %s
        WHERE id = %s
        """

        cursor.execute(
            query,
            (category, description, amount, expense_id)
        )

        conn.commit()
        cursor.close()

        print("Expense updated successfully!")

    except ValueError:
        print("Please enter a valid ID and amount.")


# Delete an expense
def delete_expense(conn):
    try:
        expense_id = int(input("Enter expense ID to delete: "))

        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM expenses WHERE id = %s",
            (expense_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            print("Expense deleted successfully!")
        else:
            print("Expense ID not found.")

        cursor.close()

    except ValueError:
        print("Please enter a valid expense ID.")


# Calculate total expenses
def total_expenses(conn):
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    result = cursor.fetchone()

    total = result[0] if result[0] is not None else 0

    print(f"Total expenses: Rs. {total}")

    cursor.close()


# Main program
def main():
    conn = connect_database()

    if conn is None:
        return

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense by Category")
        print("4. Update Expense")
        print("5. Delete Expense")
        print("6. Calculate Total Expenses")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == '1':
            add_expense(conn)

        elif choice == '2':
            view_expenses(conn)

        elif choice == '3':
            search_expense(conn)

        elif choice == '4':
            update_expense(conn)

        elif choice == '5':
            delete_expense(conn)

        elif choice == '6':
            total_expenses(conn)

        elif choice == '7':
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")

    conn.close()
    print("Database connection closed.")


# Run the application
if __name__ == "__main__":
    main()
