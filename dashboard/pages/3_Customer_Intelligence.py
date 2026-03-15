import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import streamlit as st
import pandas as pd
import plotly.express as px

from modules.analytics import payment_preferences, rating_distribution

st.set_page_config(layout="wide")

st.title("👥 Customer Intelligence")
st.caption("Analyze customer behavior including payment preferences, ratings, spending segments, and geographic distribution.")

df = pd.read_csv("../processed_data/cleaned_data.csv")

if df.empty:
    st.warning("No data available.")
    st.stop()

# -----------------------------
# Payment Method Distribution
# -----------------------------

st.subheader("💳 Payment Method Distribution")

payment = payment_preferences(df)

fig = px.pie(
    values=payment.values,
    names=payment.index,
    title="Customer Payment Preferences"
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

# -----------------------------
# Customer Rating Distribution
# -----------------------------

st.subheader("⭐ Customer Rating Distribution")

ratings = rating_distribution(df)

fig2 = px.bar(
    x=ratings.index,
    y=ratings.values,
    color=ratings.values,
    title="Customer Ratings"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# -----------------------------
# Rating Category Distribution
# -----------------------------

if "Rating_Category" in df.columns:

    st.subheader("📊 Rating Category Analysis")

    rating_cat = df["Rating_Category"].value_counts().reset_index()
    rating_cat.columns = ["Rating_Category", "Count"]

    fig3 = px.bar(
        rating_cat,
        x="Rating_Category",
        y="Count",
        color="Count",
        title="Customer Rating Categories"
    )

    st.plotly_chart(fig3, use_container_width=True)

st.divider()

# -----------------------------
# Order Value Segments
# -----------------------------

if "Order_Value_Segment" in df.columns:

    st.subheader("💰 Customer Spending Segments")

    segments = df["Order_Value_Segment"].value_counts().reset_index()
    segments.columns = ["Order_Value_Segment", "Count"]

    fig4 = px.pie(
        segments,
        names="Order_Value_Segment",
        values="Count",
        title="Customer Order Value Segments"
    )

    st.plotly_chart(fig4, use_container_width=True)

st.divider()

# -----------------------------
# State-wise Customer Orders
# -----------------------------

if "State" in df.columns:

    st.subheader("🌍 State-wise Customer Orders")

    state_orders = (
        df.groupby("State")["Order_ID"]
        .count()
        .reset_index()
        .sort_values("Order_ID", ascending=False)
    )

    fig5 = px.bar(
        state_orders.head(10),
        x="State",
        y="Order_ID",
        color="Order_ID",
        title="Top States by Orders"
    )

    st.plotly_chart(fig5, use_container_width=True)

st.divider()

# -----------------------------
# Data Table
# -----------------------------

st.subheader("📄 Customer Data Overview")

st.dataframe(
    df[["Customer_ID", "Payment_Method", "Review_Rating", "State"]].head(50),
    use_container_width=True
)

st.download_button(
    label="Download Customer Data",
    data=df.to_csv(index=False),
    file_name="customer_data.csv",
    mime="text/csv"
)

st.divider()

# -----------------------------
# AI Insights
# -----------------------------

st.subheader("🧠 Customer Insights")

if not payment.empty:

    top_payment = payment.idxmax()

    st.info(f"💳 Most customers prefer **{top_payment}** as the payment method.")

if "Rating_Category" in df.columns:

    top_rating = df["Rating_Category"].value_counts().idxmax()

    st.info(f"⭐ Majority of customer reviews fall under **{top_rating}** ratings.")

if "Order_Value_Segment" in df.columns:

    top_segment = df["Order_Value_Segment"].value_counts().idxmax()

    st.info(f"💰 Most customers belong to the **{top_segment} spending segment**.")

if "State" in df.columns:

    top_state = df["State"].value_counts().idxmax()

    st.info(f"🌍 Highest number of orders come from **{top_state}**.")