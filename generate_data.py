import pandas as pd
import random
from datetime import datetime, timedelta
import os

os.makedirs("data", exist_ok=True)

# ---- Customers ----
customers = []
for i in range(1, 1001):
    customers.append([
        i,
        f"Customer_{i}",
        random.choice(["Kathmandu", "Pokhara", "Lalitpur", "Biratnagar"])
    ])

customers_df = pd.DataFrame(customers, columns=["customer_id", "name", "city"])
customers_df.to_csv("data/customers.csv", index=False)


# ---- Products ----
products = []
categories = ["Electronics", "Clothing", "Home", "Sports"]

for i in range(1, 201):
    products.append([
        i,
        f"Product_{i}",
        random.choice(categories),
        random.randint(500, 50000)
    ])

products_df = pd.DataFrame(products, columns=["product_id", "product_name", "category", "price"])
products_df.to_csv("data/products.csv", index=False)


# ---- Orders ----
orders = []
start_date = datetime(2024, 1, 1)

for i in range(1, 5001):
    orders.append([
        i,
        random.randint(1, 1000),
        random.randint(1, 200),
        random.randint(1, 5),
        (start_date + timedelta(days=random.randint(0, 365))).strftime("%Y-%m-%d")
    ])

orders_df = pd.DataFrame(orders, columns=[
    "order_id", "customer_id", "product_id", "quantity", "order_date"
])

orders_df.to_csv("data/orders.csv", index=False)

print("✅ Large dataset generated successfully!")