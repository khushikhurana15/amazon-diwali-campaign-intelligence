import pandas as pd
import numpy as np


# Load dataset
def load_data(file_path):

    df = pd.read_csv(file_path)

    print("Dataset Loaded Successfully")
    print("Shape:", df.shape)

    return df


# Data cleaning
def clean_data(df):

    print("Cleaning data...")

    # Remove duplicates
    df = df.drop_duplicates()

    # Convert date column
    df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y", errors="coerce")

    # Handle missing ratings
    df["Review_Rating"] = df["Review_Rating"].fillna(df["Review_Rating"].mean())

    # Handle missing reviews
    df["Review_Text"] = df["Review_Text"].fillna("No Review")

    # Ensure numeric columns
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Unit_Price_INR"] = pd.to_numeric(df["Unit_Price_INR"], errors="coerce")
    df["Total_Sales_INR"] = pd.to_numeric(df["Total_Sales_INR"], errors="coerce")

    return df


# Feature Engineering
def feature_engineering(df):

    print("Creating new features...")

    # Revenue per order
    df["Revenue_per_Order"] = df["Total_Sales_INR"]

    # Delivery success indicator
    df["Delivery_Success"] = df["Delivery_Status"].apply(
        lambda x: 1 if x == "Delivered" else 0
    )

    # Rating category
    def rating_category(rating):

        if rating >= 4:
            return "Positive"
        elif rating >= 3:
            return "Neutral"
        else:
            return "Negative"

    df["Rating_Category"] = df["Review_Rating"].apply(rating_category)

    # Order value segmentation
    def order_segment(value):

        if value < 1000:
            return "Low Value"
        elif value < 5000:
            return "Medium Value"
        else:
            return "High Value"

    df["Order_Value_Segment"] = df["Total_Sales_INR"].apply(order_segment)

    return df


# Save processed dataset
def save_processed_data(df, output_path):

    df.to_csv(output_path, index=False)

    print("Cleaned dataset saved to:", output_path)