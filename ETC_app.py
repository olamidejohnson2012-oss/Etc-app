import json
import random
import rich
from rich.panel import Panel
from rich.console import Console
from rich.table import Table
console = Console()
import os

def menu():
    from rich import print
    print(Panel("[bold blue]Expense Tracker CLI[/bold blue]", title="Version 1", border_style="white"))
    console.print("Main Menu", style="bold red")
    console.print("1. Add Expense", style="bold red")
    console.print("2. View all expenses", style="bold red")
    console.print("3. View Summary", style="bold red")
    console.print("4. Delete Expense", style="bold red")
    console.print("5. Save & Exit", style="bold red")

data_file ="expense.json"

def add_expense():
    """
    The function add_expense() adds an expense into a JSON file
    """
    date1 = int(input("Please enter the day that you are entering this expense: "))
    date2 = int(input("Please enter the month that you are entering this expense: "))
    date3 = int(input("Please enter the year that you are entering this expense: "))
    description = input("Please enter a one word description of your expense:  ")
    category = input("Enter a category for your expense: ")
    amount = float(input("Enter the amount it was: "))
        
    date = f"{date1} - {date2} - {date3}"
    new_expense = {
                "ID": random.randint(1, 99),
                "Date": date, 
                "description": description, 
                "category": category, 
                "amount": amount,
                }
    data = load_expenses()
    data.append(new_expense)
    if save_expenses(data):
        print("Expenses has been logged")
    else:
        print("Failed to save expense")


def view_all_expenses():
    """
    The function view_all_expenses() allows the user to view all expenses in JSON file
    """
    try:
        with open(data_file, "r") as file:
            expenses = json.load(file)

        if not expenses:
            print("No expenses found.")
            return

        table = Table(title="All expenses", show_lines=True)
        table.add_column("ID")
        table.add_column("Date")
        table.add_column("Description")
        table.add_column("Category")
        table.add_column("Amount")

        for expense in expenses:
            table.add_row(
                str(expense.get('ID')),
                str(expense.get('Date')), 
                expense.get('description'),
                expense.get('category'),
                str(expense.get('amount'))
                )

        console.print(table)
    except FileNotFoundError:
        print("Error: Expense file does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")

def view_summary():
    """
    The function view_summary() shows the user the categories and the sum of the categories
    """
    data = load_expenses()

    if not data:
        print("No available data")
        return

    
    category_total = {}
    for item in data:
        category = item["category"]
        amount = item["amount"]
        category_total[category] = category_total.get(category, 0) + amount
    

    table = Table(title="Summary", show_lines=True)
    table.add_column("Category")
    table.add_column("Category total")

    for category, total in category_total.items(): 
        table.add_row(
            category,
            str(total)
        )
    console.print(table)


def delete_expenses():
    """
    The function delete_expense() deletes an expense using the ID
    """
    try:
        expense_id = int(input("Enter the ID of the expense to delete: "))
        
        with open(data_file, "r") as file:
            expenses = json.load(file)

        found = False

        for expense in expenses:
            if expense["ID"] == expense_id:
                expenses.remove(expense)
                found = True
                break

        if found:
            with open(data_file, "w") as file:
                json.dump(expenses, file, indent=4)

            print("Expense deleted successfully.")
        else:
            print("Expense ID not found.")

    except FileNotFoundError:
        print("Expense file not found.")
    except ValueError:
        print("Please enter a valid ID.")

def load_expenses():
    """
    Load expenses from JSON file. Create a empty list if the file does not exist
    """        
    if not os.path.exists(data_file):
        data = []
    try:
        with open(data_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            return []
        
        return data
    except (json.JSONDecodeError, IOError):
        return []

def save_expenses(expenses):
    """
    Save list to the JSON file
    """
    try:
        with open(data_file, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)
        return True
    except IOError:
        return False


def clear():
    """
    Clears terminal upon clicking enter
    """
    input("Click on enter to continue: ")
    os.system("cls")

while True:
    menu()
    try:
        choose=int(input("Please choose between 1, 2, 3, 4, 5: "))
        
        if choose == 1:
            add_expense()
        elif choose == 2:
            view_all_expenses()
        elif choose == 3:
            view_summary()
        elif choose == 4:
            delete_expenses()
        else:
            print("Succesfully left ETC_app")
            break
    except Exception:
        False
    clear()

