import pandas as pd
from modules.analytics import *
from modules.insights_engine import generate_insights

df = pd.read_csv("processed_data/cleaned_data.csv")


print("\nCAMPAIGN KPIs\n")

kpis = campaign_kpis(df)

for key, value in kpis.items():
    print(f"{key}: {value}")


print("\nTOP PRODUCTS\n")

print(top_products(df))


print("\nCATEGORY PERFORMANCE\n")

print(category_performance(df))

print("\nAUTOMATED CAMPAIGN INSIGHTS\n")

insights = generate_insights(df)

for insight in insights:
    print("-", insight)