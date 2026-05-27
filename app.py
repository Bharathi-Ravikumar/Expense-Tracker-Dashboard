import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Expense Tracker Dashboard",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Expense Tracker Dashboard")
st.markdown(
    "Track your income, expenses, savings, and budget easily."
)

# ---------------- FILE ----------------
FILE_NAME = "expenses.csv"

if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(
        columns=[
            "Type",
            "Category",
            "Amount",
            "Description"
        ]
    )
    df.to_csv(FILE_NAME, index=False)

df = pd.read_csv(FILE_NAME)

# ---------------- SIDEBAR ----------------
st.sidebar.header("➕ Add Transaction")

transaction_type = st.sidebar.selectbox(
    "Transaction Type",
    ["Income", "Expense"]
)

category = st.sidebar.selectbox(
    "Category",
    [
        "Food",
        "Travel",
        "Shopping",
        "Bills",
        "Education",
        "Entertainment",
        "Salary",
        "Other"
    ]
)

amount = st.sidebar.number_input(
    "Amount (₹)",
    min_value=0
)

description = st.sidebar.text_input(
    "Description"
)

add_button = st.sidebar.button(
    "Add Transaction"
)

# ---------------- ADD DATA ----------------
if add_button:

    new_data = pd.DataFrame(
        [[
            transaction_type,
            category,
            amount,
            description
        ]],
        columns=df.columns
    )

    df = pd.concat(
        [df, new_data],
        ignore_index=True
    )

    df.to_csv(FILE_NAME, index=False)

    st.success(
        "Transaction Added Successfully ✅"
    )

# ---------------- CALCULATIONS ----------------
income = df[df["Type"] == "Income"][
    "Amount"
].sum()

expense = df[df["Type"] == "Expense"][
    "Amount"
].sum()

balance = income - expense

# ---------------- METRICS ----------------
col1, col2, col3 = st.columns(3)

col1.metric(
    "💵 Total Income",
    f"₹{income}"
)

col2.metric(
    "💸 Total Expense",
    f"₹{expense}"
)

col3.metric(
    "🏦 Balance",
    f"₹{balance}"
)

# ---------------- BUDGET WARNING ----------------
budget_limit = st.number_input(
    "Set Monthly Budget (₹)",
    min_value=0
)

if budget_limit > 0:

    if expense > budget_limit:
        st.error(
            "⚠️ Budget Exceeded!"
        )

    else:
        st.success(
            "✅ Budget Under Control"
        )

# ---------------- SEARCH ----------------
search = st.text_input(
    "🔍 Search Expense"
)

filtered_df = df

if search:
    filtered_df = df[
        df["Category"]
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]

# ---------------- TABLE ----------------
st.subheader(
    "📜 Expense History"
)

st.dataframe(
    filtered_df,
    use_container_width=True
)

# ---------------- DELETE ----------------
st.subheader(
    "🗑 Delete Transaction"
)

if not df.empty:

    delete_index = st.number_input(
        "Enter Row Number to Delete",
        min_value=0,
        max_value=len(df)-1,
        step=1
    )

    if st.button(
        "Delete Transaction"
    ):

        df = df.drop(
            delete_index
        ).reset_index(drop=True)

        df.to_csv(
            FILE_NAME,
            index=False
        )

        st.success(
            "Deleted Successfully ✅"
        )

# ---------------- CHARTS ----------------
st.subheader(
    "📊 Expense Analysis"
)

expense_df = df[
    df["Type"] == "Expense"
]

if not expense_df.empty:

    category_expense = (
        expense_df
        .groupby("Category")
        ["Amount"]
        .sum()
    )

    col1, col2 = st.columns(2)

    with col1:

        fig1, ax1 = plt.subplots()

        ax1.pie(
            category_expense,
            labels=category_expense.index,
            autopct="%1.1f%%"
        )

        ax1.set_title(
            "Expense Distribution"
        )

        st.pyplot(fig1)

    with col2:

        fig2, ax2 = plt.subplots()

        ax2.bar(
            category_expense.index,
            category_expense.values
        )

        ax2.set_title(
            "Category-wise Expenses"
        )

        plt.xticks(rotation=45)

        st.pyplot(fig2)

# ---------------- DOWNLOAD CSV ----------------
st.subheader(
    "⬇ Download Expense Report"
)

csv = df.to_csv(index=False)

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="expenses_report.csv",
    mime="text/csv"
)