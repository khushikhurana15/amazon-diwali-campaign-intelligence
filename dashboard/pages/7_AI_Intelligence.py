import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="AI Campaign Intelligence", page_icon="🤖", layout="wide")

st.title("🤖 AI Campaign Intelligence")
st.caption("AI-powered analytics for campaign performance insights")

# --------------------------------
# LOAD DATA
# --------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "..", "processed_data", "cleaned_data.csv")

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"])
    return df

df = load_data()

# --------------------------------
# AI INSIGHT ENGINE
# --------------------------------

st.header("🧠 AI Insight Engine")

top_category = df.groupby("Product_Category")["Total_Sales_INR"].sum().idxmax()
top_product = df.groupby("Product_Name")["Total_Sales_INR"].sum().idxmax()
top_state = df.groupby("State")["Total_Sales_INR"].sum().idxmax()
top_payment = df["Payment_Method"].value_counts().idxmax()

delivery_success = (
    df["Delivery_Status"].value_counts(normalize=True).get("Delivered", 0) * 100
)

insights = [
    f"📦 **{top_category}** is the highest revenue generating product category.",
    f"🏆 **{top_product}** is the top selling product in the campaign.",
    f"🌍 **{top_state}** generated the highest regional sales.",
    f"💳 **{top_payment}** is the most preferred payment method.",
    f"🚚 Delivery success rate is **{delivery_success:.2f}%**."
]

for insight in insights:
    st.info(insight)

st.divider()

# --------------------------------
# AUTOMATED BUSINESS REPORT
# --------------------------------

st.header("📊 Automated Business Report")

total_orders = df.shape[0]
total_revenue = df["Total_Sales_INR"].sum()
avg_order = df["Total_Sales_INR"].mean()

report = f"""
### Campaign Performance Summary

Total Orders: **{total_orders:,}**

Total Revenue: **₹{total_revenue:,.0f}**

Average Order Value: **₹{avg_order:,.0f}**

Top Category: **{top_category}**

Top Product: **{top_product}**

Top Region: **{top_state}**

Preferred Payment Method: **{top_payment}**

Delivery Success Rate: **{delivery_success:.2f}%**
"""

st.markdown(report)

st.divider()

# --------------------------------
# CHAT WITH YOUR DATA
# --------------------------------

st.header("💬 Chat With Your Data")

question = st.text_input("Ask a question about the campaign data")

if question:

    q = question.lower()

    if "top product" in q:
        st.success(f"The top selling product is **{top_product}**.")

    elif "top category" in q:
        st.success(f"The highest revenue category is **{top_category}**.")

    elif "revenue" in q:
        st.success(f"Total campaign revenue is **₹{total_revenue:,.0f}**.")

    elif "payment" in q:
        st.success(f"The most used payment method is **{top_payment}**.")

    elif "state" in q or "region" in q:
        st.success(f"The highest sales came from **{top_state}**.")

    else:
        st.warning("Sorry, I couldn't understand the question. Try asking about revenue, product, category, or region.")

st.divider()

# --------------------------------
# STRATEGIC AI RECOMMENDATIONS
# --------------------------------

st.header("🚀 AI Strategic Recommendations")

st.success("Increase marketing spend on top performing categories.")
st.success("Promote digital payment methods to improve checkout speed.")
st.success("Focus logistics improvements in regions with lower delivery performance.")
st.success("Bundle slow-moving products with top sellers to increase sales.")