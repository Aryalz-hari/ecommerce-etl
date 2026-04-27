import os
from config import BASE_DIR
import pandas as pd

REPORT_PATH = os.path.join(BASE_DIR, "reports")

def generate_reports(df):
    try:
        os.makedirs(REPORT_PATH, exist_ok=True)

        # 1. Revenue by category
        category_report = df.groupby("category")["total_price"].sum()
        category_report.to_csv(os.path.join(REPORT_PATH, "category_sales.csv"))

        # 2. Top customers
        customer_report = df.groupby("name")["total_price"].sum().sort_values(ascending=False)
        customer_report.to_csv(os.path.join(REPORT_PATH, "top_customers.csv"))

        # 3. Top products
        product_report = df.groupby("product_name")["quantity"].sum().sort_values(ascending=False)
        product_report.to_csv(os.path.join(REPORT_PATH, "top_products.csv"))

    except Exception as e:
        raise Exception(f"Report generation failed: {e}")