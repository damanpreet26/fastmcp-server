import json
from fastmcp import FastMCP
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "expenses.db")
CATEGORIES_PATH = os.path.join(os.path.dirname(__file__), "categories.json")


mcp = FastMCP(name="ExpenseTracker")


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
                CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                subcategory TEXT DEFAULT '',
                note TEXT DEFAULT '',
                amount REAL NOT NULL,
                date TEXT NOT NULL
            )
            """)
init_db()



@mcp.tool
def  add_expense(date, amount, category, subcategory='', note=''):
    """ we use this function to add an expense to the database. It takes the date, amount, category, subcategory, and note as parameters and inserts them into the expenses table. """
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "INSERT INTO expenses (date, amount, category, subcategory, note) VALUES (?, ?, ?, ?, ?)",
            (date, amount, category, subcategory, note)
        )

    return {
        "status": "success",
        "message": "Expense added successfully.",
        "id": cursor.lastrowid
    }

@mcp.tool
def list_expenses(start_date,end_date): 
    """ we use this function to list all expenses from the database between two dates. """
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute("SELECT * FROM expenses where date >= ? AND date <= ? ORDER BY date DESC", (start_date, end_date))
        cols = [column[0] for column in cursor.description]
        expenses = [dict(zip(cols, row)) for row in cursor.fetchall()]
    return expenses

@mcp.tool
def summary_fn(
    start_date: str,
    end_date: str,
    category: str | None = None):
    """ we use this function to get a summary of expenses by category. If a category is provided, it will return the total amount spent in that category. If no category is provided, it will return the total amount spent across all categories. """
    with sqlite3.connect(DB_PATH) as conn:
        if category:
            cursor = conn.execute(
                "SELECT SUM(amount) as total FROM expenses WHERE category = ? AND date >= ? AND date <= ?",
                (category, start_date, end_date)
            )
        else:
            cursor = conn.execute("SELECT SUM(amount) as total FROM expenses WHERE date >= ? AND date <= ?", (start_date, end_date))
        result = cursor.fetchone()
        total = result[0] if result[0] is not None else 0
    return {"category": category, "total": total}


@mcp.resource("expenses://categories", mime_type="application/json")
def get_categories():
    """ we use this function to get the list of categories from the categories.json file. """
    with open(CATEGORIES_PATH, "r") as f:
        categories = json.load(f)
    return json.dumps(categories)   

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000,
    )