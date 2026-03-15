import pandas as pd


# Campaign KPIs
def campaign_kpis(df):

    kpis = {}

    # Total Orders
    kpis["Total Orders"] = df["Order_ID"].nunique()

    # Total Revenue
    kpis["Total Revenue"] = df["Total_Sales_INR"].sum()

    # Average Order Value
    kpis["Average Order Value"] = df["Total_Sales_INR"].mean()

    # Total Customers
    kpis["Total Customers"] = df["Customer_ID"].nunique()

    # Total Products Sold
    kpis["Total Products Sold"] = df["Quantity"].sum()

    # Average Customer Rating
    kpis["Average Rating"] = df["Review_Rating"].mean()

    # Delivery Success Rate
    delivery_success = df["Delivery_Success"].sum()
    total_orders = len(df)

    kpis["Delivery Success Rate"] = (delivery_success / total_orders) * 100

    return kpis


# Product Performance
def top_products(df):

    return (
        df.groupby("Product_Name")["Total_Sales_INR"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )


# Category Performance
def category_performance(df):

    return (
        df.groupby("Product_Category")["Total_Sales_INR"]
        .sum()
        .sort_values(ascending=False)
    )


# Payment Preferences
def payment_preferences(df):

    return df["Payment_Method"].value_counts()


# Rating Distribution
def rating_distribution(df):

    return df["Review_Rating"].value_counts().sort_index()


# State-wise Sales
def state_sales(df):

    return (
        df.groupby("State")["Total_Sales_INR"]
        .sum()
        .sort_values(ascending=False)
    )


# Delivery Performance
def delivery_performance(df):

    return df["Delivery_Status"].value_counts()