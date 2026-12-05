sample_expenses = [{"category": "food", "amount":18.50}, {"category":"transport", "amount":6.25},
                   {"category":"utilities","amount":24}, {"category":"food", "amount":2}]

import json
def save_expenses(expenses, filename):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)
save_expenses(sample_expenses, "sample_expenses.json")

def load_expenses(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            expenses = json.load(file)
            return expenses
    except FileNotFoundError:
        backup = {}
        return backup
    except JSONDecodeError:
        print("The file is emopty or has invalid json syntax")
print(load_expenses("sample_expenses.json"))

def add_new_expenses(category, amount, filename):
    with open(filename, "r", encoding="utf-8") as file:
        expenses = json.load(file)
    new_expense = {"category": category, "amount": amount}
    expenses.append(new_expense)
    with open(filename, "w", encoding="utf-8") as file:
     json.dump(expenses, file, indent=4)
    return expenses
print(add_new_expenses("snacks", 29, "sample_expenses.json"))

def get_total(filename):
    with open(filename, "r", encoding="utf-8") as file:
        available_expenditure = json.load(file)
        total = 0
        for expense in available_expenditure:
         total += expense["amount"]
    return total
print(get_total("sample_expenses.json"))







