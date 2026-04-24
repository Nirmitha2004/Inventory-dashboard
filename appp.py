import streamlit as st
import pandas as pd

st.title("📦 Inventory Dashboard")

df = pd.read_csv("inventory.csv")


df.columns = df.columns.str.strip().str.replace(" ", "_")


st.subheader("📋 Data")
st.write(df)


total_products = df.shape[0]
total_stock = df["Stock"].sum()
low_stock_items = df[df["Stock"] < df["Reorder_Level"]].shape[0]
total_value = (df["Stock"] * df["Price"]).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Products", total_products)
col2.metric("Total Stock", total_stock)
col3.metric("Low Stock Items", low_stock_items)
col4.metric("Total Value (₹)", total_value)


st.subheader("🚨 Low Stock Alerts")

low_stock_df = df[df["Stock"] < df["Reorder_Level"]]

if not low_stock_df.empty:
    st.error("⚠️ Some items need restocking")
    st.write(low_stock_df)
else:
    st.success("✅ All stock levels are good")


st.subheader("📊 Stock by Category")
st.bar_chart(df.groupby("Category")["Stock"].sum())