import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import streamlit as st
import pandas as pd
import plotly.express as px

from modules.analytics import state_sales

st.set_page_config(layout="wide")

st.title("🌍 Regional Intelligence")
st.caption("Understand geographic sales performance and identify top-performing regions during the campaign.")

df = pd.read_csv("../processed_data/cleaned_data.csv")

if df.empty:
    st.warning("No data available.")
    st.stop()

# -------------------------
# State Revenue
# -------------------------

st.subheader("💰 State-wise Revenue")

state = state_sales(df).reset_index().sort_values("Total_Sales_INR", ascending=False)

fig = px.bar(
    state,
    x="State",
    y="Total_Sales_INR",
    color="Total_Sales_INR",
    title="Revenue by State"
)

fig.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(state, use_container_width=True)

st.download_button(
    label="Download State Revenue Data",
    data=state.to_csv(index=False),
    file_name="state_revenue.csv",
    mime="text/csv"
)

st.divider()

# -------------------------
# Orders by State
# -------------------------

st.subheader("📦 Orders by State")

state_orders = (
    df.groupby("State")["Order_ID"]
    .count()
    .reset_index()
    .sort_values("Order_ID", ascending=False)
)

fig2 = px.bar(
    state_orders.head(10),
    x="State",
    y="Order_ID",
    color="Order_ID",
    title="Top States by Number of Orders"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# -------------------------
# Regional Revenue Share
# -------------------------

st.subheader("📊 Regional Revenue Share")

fig3 = px.pie(
    state.head(10),
    names="State",
    values="Total_Sales_INR",
    title="Revenue Share by Top States"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# -------------------------
# AI Insights
# -------------------------

st.subheader("🧠 Regional Insights")

if not state.empty:

    top_state = state.iloc[0]["State"]
    top_revenue = state.iloc[0]["Total_Sales_INR"]

    st.info(f"🏆 **{top_state}** generates the highest revenue in the campaign.")

if not state_orders.empty:

    top_order_state = state_orders.iloc[0]["State"]

    st.info(f"📦 **{top_order_state}** has the highest number of orders.")

st.info("🌍 Businesses should focus marketing campaigns in high-performing states to maximize sales impact.")