import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("📈 Sales Intelligence")
st.caption("Analyze revenue trends, sales performance, and order value patterns during the campaign.")

df = pd.read_csv("../processed_data/cleaned_data.csv")

if df.empty:
    st.warning("No data available.")
    st.stop()

# --------------------------------
# Revenue Trend Over Time
# --------------------------------

st.subheader("📅 Revenue Trend Over Time")

if "Date" in df.columns:

    df["Date"] = pd.to_datetime(df["Date"])

    revenue_trend = (
        df.groupby("Date")["Total_Sales_INR"]
        .sum()
        .reset_index()
        .sort_values("Date")
    )

    fig = px.line(
        revenue_trend,
        x="Date",
        y="Total_Sales_INR",
        title="Daily Revenue Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

st.divider()

# --------------------------------
# Orders Per Day
# --------------------------------

st.subheader("📦 Orders Per Day")

orders_day = (
    df.groupby("Date")["Order_ID"]
    .count()
    .reset_index()
    .sort_values("Date")
)

fig2 = px.bar(
    orders_day,
    x="Date",
    y="Order_ID",
    color="Order_ID",
    title="Number of Orders Per Day"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# --------------------------------
# Revenue Distribution
# --------------------------------

st.subheader("💰 Revenue Distribution")

fig3 = px.histogram(
    df,
    x="Total_Sales_INR",
    nbins=30,
    title="Revenue Distribution per Order"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# --------------------------------
# Order Value Segments
# --------------------------------

if "Order_Value_Segment" in df.columns:

    st.subheader("🛍️ Order Value Segments")

    segments = df["Order_Value_Segment"].value_counts().reset_index()
    segments.columns = ["Order_Value_Segment", "Orders"]

    fig4 = px.pie(
        segments,
        names="Order_Value_Segment",
        values="Orders",
        title="Order Value Segmentation"
    )

    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# --------------------------------
# Top Revenue Days
# --------------------------------

st.subheader("🔥 Top Revenue Days")

top_days = (
    df.groupby("Date")["Total_Sales_INR"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig5 = px.bar(
    top_days,
    x="Date",
    y="Total_Sales_INR",
    color="Total_Sales_INR",
    title="Top Revenue Days"
)

st.plotly_chart(fig5, use_container_width=True)

st.dataframe(top_days, use_container_width=True)

st.download_button(
    label="Download Revenue Data",
    data=top_days.to_csv(index=False),
    file_name="top_revenue_days.csv",
    mime="text/csv"
)

st.divider()

# --------------------------------
# AI Sales Insights
# --------------------------------

st.subheader("🧠 Sales Insights")

if not top_days.empty:

    peak_day = top_days.iloc[0]["Date"]
    peak_revenue = top_days.iloc[0]["Total_Sales_INR"]

    st.info(f"📅 Highest revenue was generated on **{peak_day.date()}** with sales of **₹{peak_revenue:,.0f}**.")

avg_order_value = df["Revenue_per_Order"].mean()

st.info(f"💰 Average revenue per order is **₹{avg_order_value:,.2f}**.")

top_segment = df["Order_Value_Segment"].value_counts().idxmax()

st.info(f"🛍️ Most customers belong to the **{top_segment} order value segment**.")