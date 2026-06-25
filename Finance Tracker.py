import json
import tkinter as tk
import datetime

expenses = []


def save_data():

    with open("expenses.json", "w") as file:
        json.dump(expenses, file)


def load_data():

    global expenses

    try:
        with open("expenses.json", "r") as file:
            expenses = json.load(file)

    except FileNotFoundError:
        expenses = []


def add_expense():

    name = item_entry.get()

    try:
        amount = float(amount_entry.get())

    except ValueError:
        total_label.config(text="Enter a number")
        return

    category = category_entry.get()

    expense = {
        "name": name,
        "amount": amount,
        "category": category,
        "date": str(datetime.date.today())
    }


    expenses.append(expense)

    save_data()


    expense_list.insert(
        tk.END,
        f"{name} - ${amount} - {category} - {datetime.date.today()}"
    )


    item_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)



def total_spent():

    total = 0

    for expense in expenses:

        if expense.get("type") != "income":


            total += expense["amount"]

    total_label.config(
        text=f"Expenses: ${total}"
    )

def add_income():

    try:
        amount = float(income_entry.get())

    except ValueError:
        total_label.config(text="Enter a number")
        return

    income = {
        "type": "income",
        "amount": amount,
        "date": str(datetime.date.today())
    }

    expenses.append(income)

    save_data()

    expense_list.insert(
        tk.END,
        f"Income: ${amount}"
    )

    income_entry.delete(0, tk.END)


def category_report():
    categories = {}

    for expense in expenses:

        if expense.get("type") != "income":

            category = expense["category"]

            if category in categories:

                categories[category] += expense["amount"]

            else:

                categories[category] = expense["amount"]

    report = ""

    for category, amount in categories.items():
        report += f"{category}: ${amount}\n"

    total_label.config(
        text=report
    )


def show_balance():

    income = 0
    expenses_total = 0

    for item in expenses:

        if item.get("type") == "income":
            income += item["amount"]

        else:
            expenses_total += item["amount"]


    balance = income - expenses_total


    total_label.config(
        text=f"Income: ${income}\nExpenses: ${expenses_total}\nBalance: ${balance}"
    )


def delete_expense():

    selected = expense_list.curselection()

    if selected:

        index = selected[0]

        expense_list.delete(index)

        del expenses[index]

        save_data()

# Load saved expenses
load_data()



# GUI

window = tk.Tk()

window.title("Finance Tracker")

window.geometry("400x500")


item_label = tk.Label(window, text="Expense Name")
item_label.pack()


item_entry = tk.Entry(window)
item_entry.pack()



amount_label = tk.Label(window, text="Amount")
amount_label.pack()


amount_entry = tk.Entry(window)
amount_entry.pack()



category_label = tk.Label(window, text="Category")
category_label.pack()


category_entry = tk.Entry(window)
category_entry.pack()

income_label = tk.Label(window, text="Income")

income_label.pack()

income_entry = tk.Entry(window)

income_entry.pack()

income_button = tk.Button(
    window,
    text="Add Income",
    command=add_income
)

income_button.pack()


add_button = tk.Button(
    window,
    text="Add Expense",
    command=add_expense
)

add_button.pack()



expense_list = tk.Listbox(window)

expense_list.pack()

for expense in expenses:

    if expense.get("type") == "income":

        expense_list.insert(
            tk.END,
            f"Income: ${expense['amount']}"
        )

    else:

        expense_list.insert(
            tk.END,
            f"{expense['name']} - ${expense['amount']} - {expense['category']} - {expense['date']}"
        )

delete_button = tk.Button(
    window,
    text="Delete Expense",
    command=delete_expense
)

delete_button.pack()


total_button = tk.Button(
    window,
    text="Show Total",
    command=total_spent
)

total_button.pack()



total_label = tk.Label(window, text="Total: $0")

total_label.pack()

report_button = tk.Button(
    window,
    text="Category Report",
    command=category_report
)

report_button.pack()




balance_button = tk.Button(
    window,
    text="Show Balance",
    command=show_balance
)

balance_button.pack()


window.mainloop()
