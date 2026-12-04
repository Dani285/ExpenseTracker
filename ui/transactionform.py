
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from tkcalendar import DateEntry

from models.transaction import Transaction

CATEGORIES = [
    "Food",
    "Transport",
    "Housing",
    "Shopping",
    "Entertainment",
    "Health",
    "Education",
    "Bills",
    "Other"
]

INCOME_SOURCES = [
    "Salary",
    "Freelance",
    "Business",
    "Investments",
    "Rental Income",
    "Other"
]

class TransactionForm(ttk.LabelFrame):

    def __init__(self, parent, on_add):
        super().__init__(
            parent,
            text="Add Transaction",
            padding=12
        )

        self.on_add = on_add
        self.build_form()

    def build_form(self):


        ttk.Label(self, text="Description").grid(
            row=0, column=0, sticky="w"
        )

        self.title_entry = ttk.Entry(self, width=20)
        self.title_entry.grid(row=1, column=0, padx=5)


        ttk.Label(self, text="Amount").grid(
            row=0, column=1, sticky="w"
        )

        self.amount_entry = ttk.Entry(self, width=12)
        self.amount_entry.grid(row=1, column=1, padx=5)


        ttk.Label(self, text="Type").grid(
            row=0, column=2, sticky="w"
        )

        self.transaction_type = tk.StringVar(value="Expense")

        self.type_combo = ttk.Combobox(
            self,
            textvariable=self.transaction_type,
            values=["Expense", "Income"],
            state="readonly",
            width=12
        )

        self.type_combo.grid(row=1, column=2, padx=5)

        self.type_combo.bind(
            "<<ComboboxSelected>>",
            self.update_categories
        )


        ttk.Label(self, text="Category / Source").grid(
            row=0, column=3, sticky="w"
        )

        self.category = tk.StringVar(value="Food")

        self.category_combo = ttk.Combobox(
            self,
            textvariable=self.category,
            values=CATEGORIES,
            state="readonly",
            width=15
        )

        self.category_combo.grid(row=1, column=3, padx=5)


        ttk.Label(self, text="Date").grid(
            row=0, column=4, sticky="w"
        )

        self.date_entry = DateEntry(
            self,
            width=12,
            date_pattern="yyyy-mm-dd",
            maxdate=date.today()
        )

        self.date_entry.grid(row=1, column=4, padx=5)


        ttk.Button(
            self,
            text="Add Transaction",
            command=self.submit
        ).grid(row=1, column=5, padx=10)


    def update_categories(self, event=None):

        if self.transaction_type.get() == "Income":

            self.category_combo["values"] = INCOME_SOURCES
            self.category.set("Salary")

        else:

            self.category_combo["values"] = CATEGORIES
            self.category.set("Food")


    def submit(self):

        title = self.title_entry.get().strip()

        amount_text = (
            self.amount_entry.get()
            .strip()
            .replace(",", ".")
        )

        try:

            amount = float(amount_text)

            if not title or amount <= 0:
                raise ValueError

            selected_date = self.date_entry.get_date()

        except (ValueError, TypeError):

            messagebox.showerror(
                "Invalid Input",
                "Enter a description and a positive amount."
            )

            return

        transaction = Transaction(
            id=None,
            title=title,
            amount=amount,
            category=self.category.get(),
            transaction_type=self.transaction_type.get(),
            transaction_date=selected_date.isoformat()
        )

        self.on_add(transaction)


        self.title_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)

        self.transaction_type.set("Expense")
        self.update_categories()
        self.date_entry.set_date(date.today())
