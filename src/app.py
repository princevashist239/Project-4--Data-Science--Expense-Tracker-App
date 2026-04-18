import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page Config
st.set_page_config(page_title="Expense Tracker", layout="wide")
st.title("💰 Personal Expense Tracker Dashboard")

# Load Data [cite: 495]
try:
    df = pd.read_csv('data/cleaned_expenses.csv')
    df['Date'] = pd.to_datetime(df['Date'])
except FileNotFoundError:
    st.error("Data not found. Please run data_generator.py and preprocessing.py first!")
    st.stop()

# Sidebar Filters [cite: 502]
st.sidebar.header("Filter Options")
selected_month = st.sidebar.multiselect("Select Month", options=df['Month'].unique(), default=df['Month'].unique())
type_filter = st.sidebar.selectbox("Transaction Type", ["All", "Expense", "Income"])

# Filtering Logic
filtered_df = df[df['Month'].isin(selected_month)]
if type_filter != "All":
    filtered_df = filtered_df[filtered_df['Type'] == type_filter]

# Metrics [cite: 63]
total_income = filtered_df[filtered_df['Type'] == 'Income']['Amount'].sum()
total_expense = filtered_df[filtered_df['Type'] == 'Expense']['Amount'].sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total Income", f"₹{total_income:,}")
col2.metric("Total Expense", f"₹{total_expense:,}")
col3.metric("Savings", f"₹{total_income - total_expense:,}")

# Visualizations [cite: 403, 513]
st.divider()
c1, c2 = st.columns(2)

with c1:
    st.subheader("Category Breakdown")
    fig, ax = plt.subplots()
    cat_data = filtered_df.groupby('Category')['Amount'].sum()
    cat_data.plot(kind='pie', autopct='%1.1f%%', ax=ax, startangle=140)
    ax.set_ylabel('')
    st.pyplot(fig)

with c2:
    st.subheader("Monthly Spending Trend")
    trend = filtered_df.groupby('Month_Num')['Amount'].sum()
    st.line_chart(trend)

# Data Table [cite: 511]
if st.checkbox("Show Raw Transaction Data"):
    st.write(filtered_df)