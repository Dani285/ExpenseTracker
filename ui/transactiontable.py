import tkinter as tk
from tkinter import ttk

class TransactionTable(ttk.Frame):

    def __init__(self, parent, on_delete):

        super().__init__(parent)

        self.on_delete = on_delete

        self.build_table()

    def build_table(self):

        columns = (
            "ID",
            "Date",
            "Description",
            "Category",
            "Type",
            "Amount"
        )

        self.table = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            height=14
        )

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=130,
                anchor="center"
            )

        self.table.pack(
            fill="both",
            expand=True
        )

        ttk.Button(
            self,
            text="Delete Selected",
            command=self.delete_selected
        ).pack(anchor="e", pady=8)

    def refresh(self, transactions):

        for item in self.table.get_children():

            self.table.delete(item)

        for transaction in transactions:

            self.table.insert(
                "",
                "end",
                values=(
                    transaction["id"],
                    transaction["transaction_date"],
                    transaction["title"],
                    transaction["category"],
                    transaction["transaction_type"],
                    f'{float(transaction["amount"]):.2f}'
                )
            )

    def delete_selected(self):

        selected = self.table.selection()

        transaction_id = self.table.item(
            selected[0],
            "values")[0]

        self.on_delete(int(transaction_id))
