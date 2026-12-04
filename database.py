import sqlite3
from pathlib import Path


DATABASE_PATH = Path(__file__).with_name("wisespendtracter.db")


def get_connection():

    connection = sqlite3.connect(DATABASE_PATH)

    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
                           CREATE TABLE IF NOT EXISTS transactions (

                                                                       id INTEGER PRIMARY KEY AUTOINCREMENT,

                                                                       title TEXT NOT NULL,

                                                                       amount REAL NOT NULL,

                                                                       category TEXT NOT NULL,

                                                                       transaction_type TEXT NOT NULL,

                                                                       transaction_date TEXT NOT NULL,

                                                                       notes TEXT DEFAULT ''

                           )
                           """)


def add_transaction(transaction):

    with get_connection() as connection:

        connection.execute("""

                           INSERT INTO transactions (

                               title,
                               amount,
                               category,
                               transaction_type,
                               transaction_date,
                               notes

                           )

                           VALUES (?, ?, ?, ?, ?, ?)

                           """, (

                               transaction.title,
                               transaction.amount,
                               transaction.category,
                               transaction.transaction_type,
                               transaction.transaction_date,
                               transaction.notes

                           ))


def get_all_transactions():

    with get_connection() as connection:

        return connection.execute("""

                                  SELECT *

                                  FROM transactions

                                  ORDER BY transaction_date DESC, id DESC

                                  """).fetchall()


def delete_transaction(transaction_id):

    with get_connection() as connection:

        connection.execute("""

                           DELETE FROM transactions

                           WHERE id = ?

                           """, (transaction_id,))


def get_transactions_by_month(month):

    with get_connection() as connection:

        return connection.execute("""

                                  SELECT *

                                  FROM transactions

                                  WHERE substr(transaction_date, 1, 7) = ?

                                  ORDER BY transaction_date DESC

                                  """, (month,)).fetchall()


def get_category_totals():

    with get_connection() as connection:

        return connection.execute("""

                                  SELECT category, SUM(amount) AS total

                                  FROM transactions

                                  WHERE transaction_type = 'Expense'

                                  GROUP BY category

                                  ORDER BY total DESC

                                  """).fetchall()


def get_monthly_expenses():

    with get_connection() as connection:

        return connection.execute("""

                                  SELECT

                                      substr(transaction_date, 1, 7) AS month,

                SUM(amount) AS total

                                  FROM transactions

                                  WHERE transaction_type = 'Expense'

                                  GROUP BY month

                                  ORDER BY month

                                  """).fetchall()

def get_expense_totals_by_name():

    with get_connection() as connection:

        return connection.execute("""
                                  SELECT
                                      title,
                                      SUM(amount) AS total

                                  FROM transactions

                                  WHERE transaction_type = 'Expense'

                                  GROUP BY title

                                  ORDER BY total DESC

                                  """).fetchall()


def get_income_totals_by_source():

    with get_connection() as connection:

        return connection.execute("""
                                  SELECT
                                      category AS source,
                                      SUM(amount) AS total

                                  FROM transactions

                                  WHERE transaction_type = 'Income'

                                  GROUP BY category

                                  ORDER BY total DESC

                                  """).fetchall()


def get_monthly_income():

    with get_connection() as connection:

        return connection.execute("""
                                  SELECT
                                      substr(transaction_date, 1, 7) AS month,
                SUM(amount) AS total

                                  FROM transactions

                                  WHERE transaction_type = 'Income'

                                  GROUP BY month

                                  ORDER BY month

                                  """).fetchall()
