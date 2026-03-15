import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

import streamlit as st
import pandas as pd
import plotly.express as px

from modules.analytics import top_products, category_performance

st.set_page_config(layout="wide")
st.title("📦 Product Intelligence")
st.caption("Deep dive into product performance during the Diwali campaign including revenue drivers, category trends, and product demand patterns.")
df = pd.read_csv("../processed_data/cleaned_data.csv")

if df.empty:
    st.warning("No data available for analysis.")
    st.stop()
st.subheader("Top Revenue Generating Products")

top_prod = top_products(df).reset_index()

fig = px.bar(
    top_prod,
    x="Product_Name",
    y="Total_Sales_INR",
    color="Total_Sales_INR",
    title="Top Products by Revenue"
)
fig.update_layout(xaxis_tickangle=-45)
st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Category Performance")

cat = category_performance(df).reset_index().sort_values("Total_Sales_INR", ascending=False)

fig2 = px.bar(
    cat,
    x="Product_Category",
    y="Total_Sales_INR",
    color="Total_Sales_INR",
    title="Revenue by Product Category"
)
st.plotly_chart(fig2, use_container_width=True)
st.divider()

st.subheader("📊 Product Demand (Units Sold)")

product_units = (
    df.groupby("Product_Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_units = px.bar(
    product_units,
    x="Product_Name",
    y="Quantity",
    color="Quantity",
    title="Top Products by Units Sold"
)
fig_units.update_layout(xaxis_tickangle=-45)
st.plotly_chart(fig_units, use_container_width=True)
st.dataframe(
    product_units.sort_values("Quantity", ascending=False),
    use_container_width=True
)
st.caption("Download the product demand dataset for offline analysis.")
st.download_button(
    label="Download Product Demand Data",
    data=product_units.to_csv(index=False),
    file_name="top_products_units.csv",
    mime="text/csv"
)

st.divider()

st.subheader("⭐ Product Rating vs Revenue")

if "Review_Rating" in df.columns:

    rating_revenue = (
        df.groupby("Product_Name")
        .agg({
            "Total_Sales_INR": "sum",
            "Review_Rating": "mean"
        })
        .reset_index()
    )

    fig_rating = px.scatter(
    rating_revenue,
    x="Review_Rating",
    y="Total_Sales_INR",
    size="Total_Sales_INR",
    color="Total_Sales_INR",
    hover_data=["Product_Name"],
    title="Product Rating vs Revenue"
)

    st.plotly_chart(fig_rating, use_container_width=True)

else:
    st.warning("Review rating data not available.")
st.divider()

st.subheader("📦 Category Market Share")

cat_share = (
    df.groupby("Product_Category")["Total_Sales_INR"]
    .sum()
    .reset_index()
)

fig_share = px.pie(
    cat_share,
    names="Product_Category",
    values="Total_Sales_INR",
    title="Category Revenue Share"
)

st.plotly_chart(fig_share, use_container_width=True)
st.divider()

st.subheader("🧠 Product Intelligence Insights")
if not product_units.empty:

    top_product = product_units.iloc[0]["Product_Name"]
    top_category = cat_share.sort_values("Total_Sales_INR", ascending=False).iloc[0]["Product_Category"]

    st.info(f"🚀 {top_product} is the most demanded product during the campaign.")
    st.info(f"📦 {top_category} category contributes the highest revenue.")
    st.info("⭐ Products with high ratings but lower revenue represent potential marketing opportunities.")