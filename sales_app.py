import streamlit as st
import pandas as pd

# -------------------------------
# Title & Description
# -------------------------------
st.title("📊 Sales Summary Dashboard")
st.subheader("Filter and visualize sales data by category")

# -------------------------------
# Create Dataset
# -------------------------------
data = {
    "Product": ["Laptop", "Phone", "Shirt", "Shoes", "Watch", "Tablet"],
    "Category": ["Electronics", "Electronics", "Clothing", "Clothing", "Accessories", "Electronics"],
    "Sales": [50000, 30000, 8000, 12000, 15000, 20000]
}

df = pd.DataFrame(data)

# -------------------------------
# Sidebar Filter
# -------------------------------
st.sidebar.header("Filter Options")

category = st.sidebar.selectbox(
    "Select Category",
    options=["All"] + list(df["Category"].unique())
)

# -------------------------------
# Filter Data
# -------------------------------
if category == "All":
    filtered_df = df
else:
    filtered_df = df[df["Category"] == category]

# -------------------------------
# Display Data
# -------------------------------
st.write("### Filtered Sales Data")
st.dataframe(filtered_df)

# -------------------------------
# Line Chart
# -------------------------------
st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])
