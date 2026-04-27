import pandas as pd
from config import DATA_PATH
import os

def extract_data():
    try:
        orders = pd.read_csv(os.path.join(DATA_PATH, "orders.csv"))
        customers = pd.read_csv(os.path.join(DATA_PATH, "customers.csv"))
        products = pd.read_csv(os.path.join(DATA_PATH, "products.csv"))

        return orders, customers, products

    except Exception as e:
        raise Exception(f"Extraction failed: {e}")