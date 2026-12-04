
import tkinter as tk

from tkinter import ttk, messagebox

from database import (add_transaction,delete_transaction,get_all_transactions)

from services.financeservice import calculate_totals

from ui.transactionform import TransactionForm

from ui.transactiontable import TransactionTable

from charts import (
    show_category_chart,
    show_expense_name_chart,
    show_income_chart,
    show_monthly_chart,
    show_monthly_income_chart
)

class Dashboard:

    def __init__(self, root):

        self.root = root

        self.root.title("Expense Tracker")

        self.root.geometry("1100x1100")

        self.root.minsize(900, 600)

        self.root.configure(bg="#f1f4f9")

        self.build_dashboard()

        self.refresh()

    def build_dashboard(self):

        header = tk.Frame(
            self.root,
            height=100
        )

        header.pack(fill="x")

        self.cards = tk.Frame(
            self.root,
            bg="#f1f4f9",
            padx=15,
            pady=15
        )

        self.cards.pack(fill="x")

        self.income_label = self.create_card(
            "INCOME"
        )

        self.expense_label = self.create_card(
            "EXPENSES"
        )

        self.balance_label = self.create_card(
            "BALANCE"
        )

        self.form = TransactionForm(
            self.root,
            self.add_new_transaction
        )

        self.form.pack(
            fill="x",
            padx=15,
            pady=10
        )

        self.table = TransactionTable(
            self.root,
            self.remove_transaction
        )

        self.table.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        chart_frame = ttk.LabelFrame(self.root)

        chart_frame.pack(
            fill="x",
            padx=15,
            pady=10)
        ttk.Button(
            chart_frame,
            text="Expenses by Category",
            command=show_category_chart
        ).grid(row=0, column=0, padx=6, pady=6, sticky="ew")

        ttk.Button(
            chart_frame,
            text="Expenses by Name",
            command=show_expense_name_chart
        ).grid(row=0, column=1, padx=6, pady=6, sticky="ew")

        ttk.Button(
            chart_frame,
            text="Income by Source",
            command=show_income_chart
        ).grid(row=0, column=2, padx=6, pady=6, sticky="ew")




        ttk.Button(
            chart_frame,
            text="Monthly Expenses",
            command=show_monthly_chart
        ).grid(row=1, column=0, padx=6, pady=6, sticky="ew")


        ttk.Button(
            chart_frame,
            text="Monthly Income",
            command=show_monthly_income_chart
        ).grid(row=1, column=1, padx=6, pady=6, sticky="ew")

        for column in range(3):
            chart_frame.columnconfigure(
            column,
            weight=1
        )

    def create_card(self, title):

        card = tk.Frame(
            self.cards,
            bg="white",
            padx=20,
            pady=15
        )

        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=7
        )

        tk.Label(
            card,
            text=title,
            bg="white",
            fg="#667085",
            font=("Arial", 10, "bold")
        ).pack()

        label = tk.Label(
            card,
            text="0.00",
            bg="white",
            fg="#202b3c",
            font=("Arial", 21, "bold")
        )

        label.pack(pady=8)

        return label

    def add_new_transaction(self, transaction):

        add_transaction(transaction)

        self.refresh()

    def remove_transaction(self, transaction_id):
            delete_transaction(transaction_id)
            self.refresh()

    def refresh(self):

        transactions = get_all_transactions()

        totals = calculate_totals(transactions)

        self.income_label.config(
            text=f'€{totals["income"]:,.2f}'
        )

        self.expense_label.config(
            text=f'€{totals["expenses"]:,.2f}'
        )

        self.balance_label.config(
            text=f'€{totals["balance"]:,.2f}'
        )

        self.table.refresh(transactions)
