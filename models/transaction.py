from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class Transaction:

    id: Optional[int]

    title: str
    amount: float

    category: str
    transaction_type: str

    transaction_date: str

    notes: str = ""

    def is_expense(self):
        return self.transaction_type == "Expense"

    def is_income(self):
        return self.transaction_type == "Income"
