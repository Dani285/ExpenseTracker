
from database import get_all_transactions

def calculate_totals(transactions=None):

    if transactions is None:
        transactions = get_all_transactions()

    total_income = 0.0
    total_expenses = 0.0

    for transaction in transactions:

        amount = float(transaction["amount"])

        if transaction["transaction_type"] == "Income":

            total_income += amount

        elif transaction["transaction_type"] == "Expense":

            total_expenses += amount

    balance = total_income - total_expenses

    return {
        "income": total_income,
        "expenses": total_expenses,
        "balance": balance
    }


def calculate_average_expense():

    transactions = get_all_transactions()

    expenses = [
        float(t["amount"])
        for t in transactions
        if t["transaction_type"] == "Expense"
    ]

    if not expenses:
        return 0.0

    return sum(expenses) / len(expenses)


def get_largest_expense():

    transactions = get_all_transactions()

    expenses = [
        t for t in transactions
        if t["transaction_type"] == "Expense"
    ]

    if not expenses:
        return None

    return max(expenses, key=lambda t: float(t["amount"]))


def calculate_transaction_count():

    return len(get_all_transactions())
