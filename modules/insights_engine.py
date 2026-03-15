def generate_insights(df):

    insights = []

    # Top category
    top_category = (
        df.groupby("Product_Category")["Total_Sales_INR"]
        .sum()
        .idxmax()
    )

    insights.append(f"{top_category} category generated the highest revenue during the campaign.")

    # Top product
    top_product = (
        df.groupby("Product_Name")["Total_Sales_INR"]
        .sum()
        .idxmax()
    )

    insights.append(f"{top_product} was the top revenue generating product.")

    # Top state
    top_state = (
        df.groupby("State")["Total_Sales_INR"]
        .sum()
        .idxmax()
    )

    insights.append(f"{top_state} recorded the highest sales during the campaign.")

    # Payment preference
    top_payment = df["Payment_Method"].value_counts().idxmax()

    insights.append(f"{top_payment} was the most preferred payment method.")

    # Delivery success rate
    delivery_success_rate = (df["Delivery_Success"].mean()) * 100

    insights.append(
        f"Delivery success rate during the campaign was {delivery_success_rate:.2f}%."
    )

    # Customer satisfaction
    avg_rating = df["Review_Rating"].mean()

    insights.append(
        f"Average customer satisfaction rating was {avg_rating:.2f} out of 5."
    )

    return insights