import pandas as pd

def transform_data(orders, customers, products):
    try:
        # Clean data
        orders = orders.dropna()
        customers = customers.drop_duplicates()
        products = products.drop_duplicates()

        # Merge datasets
        df = orders.merge(customers, on="customer_id") \
                   .merge(products, on="product_id")

        # Feature engineering
        df["total_price"] = df["quantity"] * df["price"]

        # Convert date
        df["order_date"] = pd.to_datetime(df["order_date"])

        return df

    except Exception as e:
        raise Exception(f"Transformation failed: {e}")