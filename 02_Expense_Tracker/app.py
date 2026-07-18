import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰"
)

st.title("💰 Expense Tracker")

st.write("Track your daily expenses easily.")

file = "expenses.csv"

# Create CSV file
if not os.path.exists(file):
    df = pd.DataFrame(
        columns=["Date", "Category", "Amount", "Description"]
    )
    df.to_csv(file, index=False)


st.subheader("➕ Add Expense")

date = st.date_input("Date")

category = st.selectbox(
    "Category",
    ["Food", "Travel", "Shopping", "Bills", "Other"]
)

amount = st.number_input(
    "Amount (₹)",
    min_value=0.0
)

description = st.text_input("Description")


if st.button("Add Expense"):

    new_expense = pd.DataFrame(
        {
            "Date": [date],
            "Category": [category],
            "Amount": [amount],
            "Description": [description]
        }
    )

    old_data = pd.read_csv(file)

    updated_data = pd.concat(
        [old_data, new_expense],
        ignore_index=True
    )

    updated_data.to_csv(
        file,
        index=False
    )

    st.success("Expense Added Successfully!")


st.subheader("📋 Expense History")

data = pd.read_csv(file)

st.dataframe(data)


total = data["Amount"].sum()

st.subheader("💰 Total Spending")

st.success(f"Total Expense: ₹ {total}")