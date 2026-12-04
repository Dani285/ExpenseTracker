
import matplotlib.pyplot as plt

from database import (get_category_totals,get_monthly_expenses,get_expense_totals_by_name,
    get_income_totals_by_source,get_monthly_income)

def create_bar_chart(
        title,
        labels,
        values,
        xlabel,
        horizontal=False
):

    if not values:

        print("No data available for this chart.")

        return

    fig, ax = plt.subplots(figsize=(10, 5))

    if horizontal:

        bars = ax.barh(labels, values)

        ax.bar_label(
            bars,
            fmt="%.2f",
            padding=4
        )

        ax.invert_yaxis()

    else:

        bars = ax.bar(labels, values)

        ax.bar_label(
            bars,
            fmt="%.2f",
            padding=4
        )

        ax.tick_params(
            axis="x",
            rotation=30
        )

    ax.set_title(
        title,
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel(xlabel)

    ax.set_ylabel("Amount")

    ax.grid(
        axis="x" if horizontal else "y",
        alpha=0.25
    )

    ax.set_axisbelow(True)

    fig.tight_layout()

    plt.show()

def show_category_chart():

    data = get_category_totals()

    categories = [
        row["category"] for row in data
    ]

    amounts = [
        float(row["total"]) for row in data
    ]

    create_bar_chart(
        "Expenses by Category",
        categories,
        amounts,
        "Category"
    )

def show_expense_name_chart():

    data = get_expense_totals_by_name()

    names = [
        row["title"] for row in data
    ]

    amounts = [
        float(row["total"]) for row in data
    ]

    create_bar_chart(
        "Expenses by Name",
        names,
        amounts,
        "Transaction",
        horizontal=True
    )


def show_income_chart():

    data = get_income_totals_by_source()

    sources = [
        row["source"] for row in data
    ]

    amounts = [
        float(row["total"]) for row in data
    ]

    create_bar_chart(
        "Income by Source",
        sources,
        amounts,
        "Income Source"
    )


def show_monthly_chart():

    data = get_monthly_expenses()

    months = [
        row["month"] for row in data
    ]

    amounts = [
        float(row["total"]) for row in data
    ]

    create_bar_chart(
        "Monthly Expenses",
        months,
        amounts,
        "Month"
    )


def show_monthly_income_chart():

    data = get_monthly_income()

    months = [
        row["month"] for row in data
    ]

    amounts = [
        float(row["total"]) for row in data
    ]

    create_bar_chart(
        "Monthly Income",
        months,
        amounts,
        "Month"
    )
