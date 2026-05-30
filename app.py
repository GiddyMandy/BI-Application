import streamlit as st
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath("."))

from Config.database import run_query
from Dashboard.kpi_calculation import calculate_kpis
from Dashboard.charts import transaction_status,transaction_type_distribution, daily_transaction_trend

st.set_page_config(page_title="Transaction Dashboard", layout="wide")
st.title("FinTech Transaction Analysis")

query = "SELECT * FROM clean_transaction_data"
df = run_query(query)
df["date"] = pd.to_datetime(df["date"])

#siderbar for filters
st.sidebar.header("Dashboard Filters")

start_date = st.sidebar.date_input("Start Date", df["date"].min())
end_date = st.sidebar.date_input("End Date", df["date"].max())

transaction_types = st.sidebar.selectbox("Transaction Type", ["All"] + list(df["Transaction Type"].unique()))

# Filter data based on user input
filtered_df = df[(df["date"] >= pd.to_datetime(start_date)) & (df["date"] <= pd.to_datetime(end_date))]

if transaction_types != "All":
    filtered_df = filtered_df[filtered_df["Transaction Type"] == transaction_types]

#KPI sessions
kpis = calculate_kpis(filtered_df)    

col1, col2, col3= st.columns(3)
col1.metric("Total Transactions", kpis["total_transactions"])

col2.metric("Total Amount", f"${kpis['total_amount']:.2f}")

col3.metric("Successful Transactions", kpis['successful_transactions'])

col4, col5, col6 = st.columns(3)
col4.metric("Failed Transactions", kpis['failed_transactions'])
col5.metric("Failure Rate", f"{kpis['failure_rate']:.2f}%")
col6.metric("Average Latency (ms)", f"{kpis['average_latency']:.2f}")

#charts
st.subheader("Transaction Status Distribution")
fig1 = transaction_status(filtered_df)
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Transaction Type Distribution")
fig2 = transaction_type_distribution(filtered_df)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Daily Transaction Trend")
fig3 = daily_transaction_trend(filtered_df)
st.plotly_chart(fig3, use_container_width=True)

#searchable table
st.subheader("Transaction Data Table")
search_term = st.text_input("Search by Transaction ID")

table_df = filtered_df.copy()
if search_term:
    table_df = table_df[table_df["Transaction ID"].str.contains(search_term, case=False)] 

st.dataframe(table_df)