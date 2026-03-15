import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import streamlit as st
import pandas as pd
import plotly.express as px

from modules.analytics import delivery_performance

st.set_page_config(layout="wide")

st.title("🚚 Delivery Intelligence")
st.caption("Analyze delivery success, failures, and logistics performance.")

df = pd.read_csv("../processed_data/cleaned_data.csv")

if df.empty:
    st.warning("No data available.")
    st.stop()

# -----------------------
# Delivery Status
# -----------------------

st.subheader("📦 Delivery Status Distribution")

delivery = delivery_performance(df)

fig = px.pie(
    values=delivery.values,
    names=delivery.index,
    title="Delivery Status Breakdown"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------
# Delivery Success Rate
# -----------------------

if "Delivery_Success" in df.columns:

    st.subheader("✅ Delivery Success Rate")

    success_rate = df["Delivery_Success"].mean() * 100

    st.metric(
        label="Delivery Success Rate",
        value=f"{success_rate:.2f}%"
    )

st.divider()

# -----------------------
# Delivery Status by State
# -----------------------

if "State" in df.columns:

    st.subheader("🌍 Delivery Performance by State")

    state_delivery = (
        df.groupby("State")["Delivery_Success"]
        .mean()
        .reset_index()
        .sort_values("Delivery_Success", ascending=False)
    )

    fig2 = px.bar(
        state_delivery.head(10),
        x="State",
        y="Delivery_Success",
        color="Delivery_Success",
        title="Top States by Delivery Success Rate"
    )

    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# -----------------------
# AI Insights
# -----------------------

st.subheader("🧠 Delivery Insights")

if not delivery.empty:

    top_status = delivery.idxmax()

    st.info(f"🚚 Most orders fall under **{top_status}** delivery status.")

if "Delivery_Success" in df.columns:

    st.info(f"✅ Overall delivery success rate is **{success_rate:.2f}%**, indicating operational performance.")

st.info("📦 Improving logistics efficiency can increase customer satisfaction and repeat purchases.")