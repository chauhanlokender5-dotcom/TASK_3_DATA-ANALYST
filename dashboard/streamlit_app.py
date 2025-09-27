"""
Streamlit dashboard for TASK 3 DA
Run: streamlit run streamlit_app.py
"""
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Dashboard - TASK 3 DA", layout="wide")
st.title("Sales Dashboard — TASK 3 DA")

df = pd.read_csv(r"/mnt/data/TASK3_DA_repo/dataset/sales_data.csv", parse_dates=['Order Date'])

# Sidebar filters
st.sidebar.header("Filters")
years = sorted(df['Year'].unique().tolist())
year = st.sidebar.multiselect("Year", years, default=years)
regions = sorted(df['Region'].unique().tolist())
region = st.sidebar.multiselect("Region", regions, default=regions)
segments = sorted(df['Segment'].unique().tolist())
segment = st.sidebar.multiselect("Segment", segments, default=segments)

dff = df[df['Year'].isin(year) & df['Region'].isin(region) & df['Segment'].isin(segment)]

# KPI cards
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${{dff['Sales'].sum():,.0f}}")
col2.metric("Total Profit", f"${{dff['Profit'].sum():,.0f}}")
col3.metric("Average Order Value", f"${{(dff['Sales'].sum()/dff['Order ID'].nunique()):,.2f}}")

# Time series
monthly = dff.set_index('Order Date').resample('M')['Sales'].sum().reset_index()
fig_ts = px.line(monthly, x='Order Date', y='Sales', title='Monthly Sales')
st.plotly_chart(fig_ts, use_container_width=True)

# Top categories
top_cat = dff.groupby('Product Category')['Sales'].sum().reset_index().sort_values('Sales', ascending=False)
fig_bar = px.bar(top_cat, x='Product Category', y='Sales', title='Sales by Product Category')
st.plotly_chart(fig_bar, use_container_width=True)

# Regional chart (by state)
top_states = dff.groupby('State')['Sales'].sum().reset_index().sort_values('Sales', ascending=False).head(10)
fig_state = px.bar(top_states, x='State', y='Sales', title='Top 10 States by Sales')
st.plotly_chart(fig_state, use_container_width=True)

st.markdown("**Notes:** This app uses a synthetic but realistic sales dataset and demonstrates KPIs, filters, and charts recommended for the TASK 3 DA assignment.")


# End of Streamlit app
