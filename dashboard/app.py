import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import os

# Fix module path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from modules.analytics import campaign_kpis
from modules.insights_engine import generate_insights

st.set_page_config(
    page_title="Amazon Diwali Campaign Intelligence",
    page_icon="🪔",
    layout="wide"
)

# -------------------------------
# LOAD DATA
# -------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "processed_data", "cleaned_data.csv")

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# Convert Date column
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"])

# -------------------------------
# SIDEBAR FILTERS
# -------------------------------

st.sidebar.header("📊 Dashboard Filters")

category = st.sidebar.multiselect(
    "Product Category",
    df["Product_Category"].unique(),
    default=df["Product_Category"].unique()
)

payment = st.sidebar.multiselect(
    "Payment Method",
    df["Payment_Method"].unique(),
    default=df["Payment_Method"].unique()
)

delivery = st.sidebar.multiselect(
    "Delivery Status",
    df["Delivery_Status"].unique(),
    default=df["Delivery_Status"].unique()
)

# Apply filters
df = df[
    (df["Product_Category"].isin(category)) &
    (df["Payment_Method"].isin(payment)) &
    (df["Delivery_Status"].isin(delivery))
]

# Protection if dataset becomes empty
if df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# -------------------------------
# HERO HEADER
# -------------------------------

st.title("🪔 Amazon Diwali Campaign Intelligence Dashboard")
st.caption("Interactive Business Intelligence Dashboard for Diwali Campaign Analytics")

st.markdown("""
A **Business Intelligence platform** designed to analyze **Diwali campaign performance**,  
identify **revenue drivers**, and generate **AI-powered strategic insights**.

This project simulates analytics systems used by large e-commerce companies such as  
Amazon, Flipkart, Walmart, and Shopify.
""")

st.divider()

# -------------------------------
# PLATFORM OVERVIEW
# -------------------------------

st.header("📊 Platform Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.subheader("📦 Product Analytics")
    st.write("""
    • Top selling products  
    • Category performance  
    • Revenue contribution analysis
    """)

with c2:
    st.subheader("👥 Customer Insights")
    st.write("""
    • Customer rating analysis  
    • Payment preferences  
    • Customer behavior insights
    """)

with c3:
    st.subheader("🌍 Regional Intelligence")
    st.write("""
    • State level performance  
    • Geographic revenue distribution  
    • Regional demand insights
    """)

st.divider()

# -------------------------------
# KPI SNAPSHOT
# -------------------------------

st.header("📊 Campaign KPI Snapshot")

kpis = campaign_kpis(df)

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Orders", f"{kpis['Total Orders']:,}")
k2.metric("Total Revenue", f"₹{kpis['Total Revenue']:,.0f}")
k3.metric("Average Order Value", f"₹{kpis['Average Order Value']:,.0f}")
k4.metric("Customers", f"{kpis['Total Customers']:,}")

k5, k6 = st.columns(2)

k5.metric("Products Sold", f"{kpis['Total Products Sold']:,}")
k6.metric("Delivery Success Rate", f"{kpis['Delivery Success Rate']:.2f}%")

st.divider()

# -------------------------------
# AI INSIGHTS
# -------------------------------

st.header("🤖 AI Campaign Insights")

insights = generate_insights(df)

for insight in insights:
    st.info(insight)

st.divider()

# -------------------------------
# CAMPAIGN TIMELINE
# -------------------------------

st.header("🎯 Campaign Timeline")

if "Date" in df.columns:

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
        title="Daily Campaign Revenue Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("Date column not found in dataset.")

st.divider()

# -------------------------------
# TOP PRODUCTS
# -------------------------------

st.header("🏆 Top Revenue Generating Products")

top_products = (
    df.groupby("Product_Name")["Total_Sales_INR"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_products = px.bar(
    top_products,
    x="Total_Sales_INR",
    y="Product_Name",
    orientation="h",
    title="Top 10 Revenue Generating Products"
)

fig_products.update_layout(yaxis=dict(autorange="reversed"))

st.plotly_chart(fig_products, use_container_width=True)

st.divider()

# -------------------------------
# CATEGORY PERFORMANCE
# -------------------------------

st.header("📦 Category Revenue Performance")

category_sales = (
    df.groupby("Product_Category")["Total_Sales_INR"]
    .sum()
    .reset_index()
)

fig_category = px.pie(
    category_sales,
    names="Product_Category",
    values="Total_Sales_INR",
    title="Revenue Contribution by Category"
)

st.plotly_chart(fig_category, use_container_width=True)

st.divider()

# -------------------------------
# PAYMENT ANALYSIS
# -------------------------------

st.header("💳 Payment Preference Analysis")

payment_sales = (
    df.groupby("Payment_Method")["Total_Sales_INR"]
    .sum()
    .reset_index()
)

fig_payment = px.bar(
    payment_sales,
    x="Payment_Method",
    y="Total_Sales_INR",
    title="Revenue by Payment Method"
)

st.plotly_chart(fig_payment, use_container_width=True)

st.divider()

# -------------------------------
# DELIVERY PERFORMANCE
# -------------------------------

st.header("🚚 Delivery Performance Dashboard")

delivery_data = df["Delivery_Status"].value_counts().reset_index()
delivery_data.columns = ["Status", "Orders"]

fig_delivery = px.pie(
    delivery_data,
    names="Status",
    values="Orders",
    title="Delivery Status Distribution"
)

st.plotly_chart(fig_delivery, use_container_width=True)

st.divider()

# -------------------------------
# STRATEGIC RECOMMENDATIONS
# -------------------------------

st.subheader("📈 Strategic Recommendations")

st.success("Focus marketing on top 5 products driving majority revenue.")
st.success("Offer additional discounts for categories with declining sales.")
st.success("Promote digital payments to increase checkout speed.")

st.divider()

# -------------------------------
# DATA QUALITY CHECK
# -------------------------------

st.header("🔎 Data Quality Check")

st.write("Missing Values:")
st.write(df.isnull().sum())

st.write("Duplicate Orders:")
st.write(df.duplicated().sum())

# -------------------------------
# REGIONAL SALES
# -------------------------------

st.header("🌍 Regional Sales Distribution")

if "State" in df.columns:

    state_sales = (
        df.groupby("State")["Total_Sales_INR"]
        .sum()
        .reset_index()
    )

    fig_map = px.bar(
        state_sales.sort_values("Total_Sales_INR", ascending=False),
        x="State",
        y="Total_Sales_INR",
        title="Revenue by State"
    )

    st.plotly_chart(fig_map, use_container_width=True)

else:
    st.info("State column not available in dataset.")

st.divider()

# -------------------------------
# DASHBOARD NAVIGATION
# -------------------------------

st.header("🧭 Dashboard Navigation")

st.markdown("Use the **sidebar on the left** to explore the analytics modules.")

d1, d2, d3 = st.columns(3)

with d1:
    st.subheader("📊 Executive Overview")

with d2:
    st.subheader("📦 Product Intelligence")

with d3:
    st.subheader("👥 Customer Intelligence")

d4, d5 = st.columns(2)

with d4:
    st.subheader("🌍 Regional Intelligence")

with d5:
    st.subheader("🚚 Delivery Intelligence")

st.divider()

# -------------------------------
# BUSINESS VALUE
# -------------------------------

st.header("💼 Business Value")

st.markdown("""
✔ Identify top performing products  
✔ Optimize marketing campaigns  
✔ Understand customer behavior  
✔ Improve delivery operations  
✔ Generate strategic business insights
""")

st.success("Select a module from the sidebar to start exploring the campaign analytics.")