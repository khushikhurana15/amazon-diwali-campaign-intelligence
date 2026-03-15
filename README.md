🪔 Amazon Diwali Campaign Intelligence Dashboard

An AI-powered Business Intelligence platform built to analyze the performance of an e-commerce Diwali sales campaign.
The dashboard provides insights into sales trends, product performance, customer behavior, regional demand, delivery efficiency, and AI-generated business insights.

This project simulates analytics systems used by modern e-commerce companies such as Amazon, Flipkart, and Shopify to monitor and optimize marketing campaigns.

📊 Features
1️⃣ Executive Overview

Campaign KPI summary

Total orders and revenue

Average order value

Delivery success rate

Daily revenue trend analysis

2️⃣ Product Intelligence

Top revenue generating products

Category performance analysis

Product demand insights

Product rating vs revenue visualization

3️⃣ Customer Intelligence

Customer rating distribution

Payment method preferences

Customer behavior insights

4️⃣ Regional Intelligence

State-wise revenue distribution

Geographic demand patterns

Regional market insights

5️⃣ Sales Intelligence

Time-series sales analysis

Campaign revenue trends

Sales performance visualization

6️⃣ Delivery Intelligence

Delivery status distribution

Delivery success analysis

Logistics performance monitoring

7️⃣ AI Campaign Intelligence

Automated insight generation

AI-driven business recommendations

Conversational analytics (ask questions about the data)

Automated campaign performance reports

🧠 AI Capabilities

The dashboard includes an AI Insight Engine that automatically analyzes campaign data to generate:

Top-performing product categories

Best-selling products

Highest revenue regions

Customer payment preferences

Strategic business recommendations

This simulates AI-powered analytics platforms used by modern e-commerce companies.

🛠 Technology Stack
Technology	Purpose
Python	Data processing and analytics
Pandas	Data manipulation
Streamlit	Interactive dashboard development
Plotly	Data visualization
Git	Version control
GitHub	Project hosting
📁 Project Structure
amazon_diwali_campaign_intelligence
│
├── dashboard
│   ├── app.py
│   └── pages
│       ├── 1_Executive_Overview.py
│       ├── 2_Product_Intelligence.py
│       ├── 3_Customer_Intelligence.py
│       ├── 4_Regional_Intelligence.py
│       ├── 5_Sales_Intelligence.py
│       ├── 6_Delivery_Intelligence.py
│       └── 7_AI_Intelligence.py
│
├── modules
│   ├── analytics.py
│   └── insights_engine.py
│
├── processed_data
│   └── cleaned_data.csv
│
├── requirements.txt
└── README.md
⚙️ Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/yourusername/amazon-diwali-campaign-intelligence.git
2️⃣ Navigate to Project
cd amazon-diwali-campaign-intelligence
3️⃣ Create Virtual Environment
python -m venv venv

Activate environment

Mac/Linux:

source venv/bin/activate

Windows:

venv\Scripts\activate
4️⃣ Install Dependencies
pip install -r requirements.txt
5️⃣ Run Dashboard
cd dashboard
streamlit run app.py

The dashboard will open in your browser.

📈 Business Value

This dashboard demonstrates how data analytics can help businesses:

✔ Monitor marketing campaign performance
✔ Identify high-performing products
✔ Understand customer purchasing behavior
✔ Optimize logistics and delivery operations
✔ Generate AI-driven business insights

🎯 Future Improvements

Possible enhancements for the platform include:

Sales forecasting using machine learning

Customer segmentation models

Advanced AI chatbot for data queries

Real-time campaign monitoring

👩‍💻 Author

Khushi Khurana

Final Year Engineering Project – Data Analytics & Business Intelligence

⭐ Project Highlights

This project demonstrates:

End-to-end data analytics pipeline

Interactive BI dashboard

AI-powered insight generation

Real-world e-commerce campaign analytics
