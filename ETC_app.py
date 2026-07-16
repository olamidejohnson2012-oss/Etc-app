import json
import random
from rich.console import Console
console = Console()
import os


console.print("Expense Tracker CLI", style="bold red")
print("_"*20)
console.print("Main Menu", style="bold red")
console.print("1. Add Expense", style="bold red")
console.print("2. View all expenses", style="bold red")
console.print("3. View Summary", style="bold red")
console.print("4. Delete Expense", style="bold red")
console.print("5. Save & Exit", style="bold red")

data_file ="expense.json"

def add_expense():
    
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


def view_all_expense():
    try:
        with open(data_file, "r") as file:
            file.read()
    except FileNotFoundError:
        print("File does not exist")
    

def load_expenses():
    """
    Load expenses from JSON file. Create a empty list if the file does not exist
    """        
    if not os.path.exist(data_file):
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
while True:
    try:
        choose=int(input("Please choose between 1, 2, 3, 4, 5: "))
        if choose == 1:
            add_expense()
        if choose == 2:
             view_all_expense()
    except Exception:
        False
    

