import streamlit as st
import json
import random
import os
import pandas as pd

data_file = "expense.json"


def load_expenses():
    if not os.path.exists(data_file):
        return []

    try:
        with open(data_file, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, IOError):
        return []

def save_expenses(expenses):
    try:
        with open(data_file, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)
        return True
    except IOError:
        return False


st.title("Expense Tracker App")

menu = st.sidebar.radio(
    "Menu",
    ["Add Expense", "View All Expenses", "View Summary", "Delete Expense"]
)

expenses = load_expenses()

if menu == "Add Expense":
    st.header(" Add a New Expense")

    date_day = st.number_input("Day", min_value=1, max_value=31)
    date_month = st.number_input("Month", min_value=1, max_value=12)
    date_year = st.number_input("Year", min_value=1900, max_value=2026)

    description = st.text_input("Description")


    if "Category" not in st.session_state:
        st.session_state.options = ["Select category", *(expense.get("category") for expense in expenses), "Add a new category"]
        selected_category = st.selectbox("Choose a Category:", st.session_state.options)
        if selected_category == "Add a new category":
            new_option = st.text_input("Would you like to add a new category").capitalize().strip()
            category =new_option
        else:
            category = selected_category


    amount = st.number_input("Amount (£)", min_value=0.0, format="%.2f")

    if st.button("Save Expense"):
        date = f"{date_day} - {date_month} - {date_year}"
        new_expense = {
            "ID": random.randint(1, 999),
            "Date": date,
            "description": description,
            "category": category,
            "amount": amount,
        }

        data = load_expenses()
        data.append(new_expense)

        if save_expenses(data):
            st.success("Expense saved successfully!")
        else:
            st.error("Failed to save expense.")


elif menu == "View All Expenses":
    st.header("All Expenses")

    if not expenses:
        st.info("No expenses found.")
    else:
        df = pd.DataFrame(expenses)
        st.table(df)


elif menu == "View Summary":
    st.header("Expense Summary")

    data = load_expenses()

    if not data:
        st.info("No available data.")
    else:
        summary = {}
        for item in data:
            category = item["category"]
            amount = item["amount"]
            summary[category] = summary.get(category, 0) + amount

        summary_df = pd.DataFrame(
            [{"Category": cat, "Total (£)": total} for cat, total in summary.items()]
        )

        st.table(summary_df)

elif menu == "Delete Expense":
    st.header("Delete an Expense")

    expenses = load_expenses()

    if not expenses:
        st.info("No expenses to delete.")
    else:
        df = pd.DataFrame(expenses)
        st.table(df)

        delete_id = st.number_input("Enter ID to delete", min_value=1)

        if st.button("Delete"):
            updated = [exp for exp in expenses if exp["ID"] != delete_id]

            if len(updated) != len(expenses):
                save_expenses(updated)
                st.success(f"Expense with ID {delete_id} deleted.")
            else:
                st.error("Expense ID not found.")