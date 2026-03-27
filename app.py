import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Test Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Test Streamlit Dashboard")
st.caption("A small app to test charts, filters, and metrics")

# Fake data
np.random.seed(42)
dates = pd.date_range("2026-01-01", periods=60)
departments = ["Water", "Streets", "Public Health", "Transit"]

df = pd.DataFrame({
    "date": np.random.choice(dates, 300),
    "department": np.random.choice(departments, 300),
    "requests": np.random.randint(20, 200, 300),
    "resolution_hours": np.random.randint(1, 72, 300)
})

# Sidebar filter
selected_dept = st.sidebar.multiselect(
    "Select department",
    options=df["department"].unique(),
    default=df["department"].unique()
)

filtered_df = df[df["department"].isin(selected_dept)]

# Metrics
col1, col2 = st.columns(2)

col1.metric("Total Requests", int(filtered_df["requests"].sum()))
col2.metric("Avg Resolution (hrs)", round(filtered_df["resolution_hours"].mean(), 1))

# Chart
st.subheader("Requests Over Time")
chart_data = (
    filtered_df.groupby("date")["requests"]
    .sum()
    .sort_index()
)

st.line_chart(chart_data)

# Raw data
with st.expander("View raw data"):
    st.dataframe(filtered_df)