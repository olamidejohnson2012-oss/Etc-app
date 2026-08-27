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

def ETC():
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


products=[
    ["Socks",1000,1000],
    ["Shoes",10000,200],
    ["T-shirts",6000,300],
    ["Track suit",10000,200],
    ["Toy car",150000,50]
]
# Initialise an empty cart
if "cart" not in st.session_state:
    st.session_state.cart = []

if "products" not in st.session_state:
    st.session_state.products = products

def mini_eccomerce():
    st.title("Mini Eccommerce")
    st.markdown("Welcome to our Mini eccommerce shop - Use the side bar to navigate through our store.")
    menu_choice = st.sidebar.radio(
        "Menu",
            ["Add to cart", "View products", "View cart", "Checkout"])

    # Option 1: Add to cart

    if menu_choice == "Add to cart":
        st.header("Add a product to your cart")
        product_names = [product[0] for product in st.session_state.products]
        chosen_product = st.selectbox("Choose a product", product_names)
        selected_product = next(p for p in st.session_state.products if p[0] == chosen_product)
        max_quantity = selected_product[2]
        st.info(f"Price: £{selected_product[1]}: | Available Stock: {max_quantity}")
        quantity = st.number_input("How much would you like to buy", min_value = 1, max_value = max(1,max_quantity), value = 1)
        if st.button("Add to cart"):
            if max_quantity >= quantity:
                total_price = selected_product[1] * quantity
                st.session_state.cart.append([selected_product[0], quantity, total_price])
                st.success("Successfully added  to cart")
            else:
                st.error("Insuffiscient stock")

    elif menu_choice == "View products":
        st.header("View products")
        dict_product = []
        for product in products:
            dict_product.append({
                "Name": product[0],
                "Price": product[1],
                "Quantity": product[2]
                })
        df =pd.DataFrame(dict_product)
        st.table(df)

    elif menu_choice == "View cart":
        st.header("View cart")
        cart = st.session_state.cart
        dict_cart = []
        for c in cart:
            dict_cart.append({
                "Name": c[0],
                "Quantity": c[1],
                "Total cost": c[2]
            })
        cart = st.session_state.cart
        de = pd.DataFrame(dict_cart)
        st.table(de)

    elif menu_choice == "Checkout":
        st.header("Checkout")
        money = st.number_input("Enter the amount of money you have",)
        amount = 0
        cart = st.session_state.cart
        for c in cart:
            amount += c[-1]
        st.write(f"Your total cost has come to {amount}")
        if st.button("Checkout"):
            if amount > money:
                    st.error(f"The amount you entered is insufficient, you need {amount}")
            else:
                cart.clear()
                st.success("Purchase successful")


st.set_page_config(page_title="Super app: Mini eccomerce / ETC app")
st.sidebar.title("Main app Dashboard")




menu = st.sidebar.selectbox(
    "Choose application",
    ["Select an application", "ETC", "Mini eccomerce"]
)

if menu == "Select an application":
    st.title("Welcome to the Super App")
    st.write("This application contains two tools: an Expense Tracker and a Mini Ecommerce store.")
    st.write("Use the sidebar to choose which application you want to open.")
elif menu == "ETC":
    ETC()
elif menu == "Mini eccomerce":
    mini_eccomerce()