import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import streamlit as st
import pandas as pd
import plotly.express as px

from modules.analytics import campaign_kpis
from modules.insights_engine import generate_insights


st.set_page_config(layout="wide")

st.title("📊 Executive Campaign Overview")
st.caption("High-level performance summary of the Diwali campaign including revenue drivers, product leaders, and regional demand trends.")
df = pd.read_csv("../processed_data/cleaned_data.csv")
if df.empty:
    st.warning("Dataset is empty.")
    st.stop()
kpis = campaign_kpis(df)

st.markdown("### Campaign Performance KPIs")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Orders", f"{kpis['Total Orders']:,}")
c2.metric("Total Revenue", f"₹{kpis['Total Revenue']:,.0f}")
c3.metric("Average Order Value", f"₹{kpis['Average Order Value']:,.2f}")
c4.metric("Total Customers", f"{kpis['Total Customers']:,}")

c5, c6 = st.columns(2)

c5.metric("Products Sold", f"{kpis['Total Products Sold']:,}")
c6.metric("Delivery Success Rate", f"{kpis['Delivery Success Rate']:.2f}%")

st.divider()
st.markdown("### 📈 Campaign Revenue Trend")

if "Date" in df.columns:

    df["Date"] = pd.to_datetime(df["Date"])

    timeline = (
        df.groupby("Date")["Total_Sales_INR"]
        .sum()
        .reset_index()
        .sort_values("Date")
    )

    fig = px.line(
        timeline,
        x="Date",
        y="Total_Sales_INR",
        title="Daily Campaign Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

st.markdown("### 🏆 Top Revenue Generating Products")

top_products = (
    df.groupby("Product_Name")["Total_Sales_INR"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .reset_index()
)

fig_products = px.bar(
    top_products,
    x="Total_Sales_INR",
    y="Product_Name",
    orientation="h",
    title="Top 5 Revenue Drivers"
)

fig_products.update_layout(yaxis=dict(autorange="reversed"))

st.plotly_chart(fig_products, use_container_width=True)
st.divider()

st.markdown("### 📦 Revenue Contribution by Category")

category_sales = (
    df.groupby("Product_Category")["Total_Sales_INR"]
    .sum()
    .reset_index()
)

fig_category = px.pie(
    category_sales,
    names="Product_Category",
    values="Total_Sales_INR",
    title="Revenue Contribution by Product Category"
)

st.plotly_chart(fig_category, use_container_width=True)
st.divider()

st.markdown("### 🌍 Top Performing States")

if "State" in df.columns:

    state_sales = (
        df.groupby("State")["Total_Sales_INR"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig_state = px.bar(
        state_sales,
        x="State",
        y="Total_Sales_INR",
        title="Top Performing States by Campaign Revenue"
    )

    st.plotly_chart(fig_state, use_container_width=True)

else:
    st.info("State data not available.")

fig_state = px.bar(
    state_sales,
    x="State",
    y="Total_Sales_INR",
    title="Top States by Revenue"
)

st.plotly_chart(fig_state, use_container_width=True)
st.divider()
st.markdown("### 🚀 Key Revenue Drivers")

top_product = top_products.iloc[0]["Product_Name"]
top_category = category_sales.sort_values("Total_Sales_INR", ascending=False).iloc[0]["Product_Category"]
top_state = state_sales.iloc[0]["State"]

c1, c2, c3 = st.columns(3)

c1.metric("Top Product", top_product)
c2.metric("Top Category", top_category)
c3.metric("Top State", top_state)
st.divider()

st.markdown("### 🧠 Strategic Campaign Insights")

insights = generate_insights(df)

for i in insights:
    st.info(i)