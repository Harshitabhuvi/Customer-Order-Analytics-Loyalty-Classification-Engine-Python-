import pandas as pd
import logging

def process_orders(orders_df, customers_df):

    # If orders file is empty
    if orders_df.empty:
        customers_df["total_orders"] = 0
        customers_df["total_spent"] = 0.0
        customers_df["average_order_value"] = 0.0
        return customers_df

    # Convert order_date to datetime and remove invalid dates
    orders_df["order_date"] = pd.to_datetime(orders_df["order_date"], errors="coerce")
    orders_df = orders_df.dropna(subset=["order_date"])

    # Filter orders only from May 2024
    orders_df = orders_df[
        (orders_df["order_date"].dt.month == 5) &
        (orders_df["order_date"].dt.year == 2024)
    ]

    # Ignore negative order amounts
    orders_df = orders_df[orders_df["order_amount"] >= 0]

    # Only DELIVERED orders contribute
    orders_df = orders_df[orders_df["order_status"] == "DELIVERED"]

    # ---------------------------------------------------
    # Log unknown customer IDs
    # ---------------------------------------------------
    unknown_customers = orders_df[
        ~orders_df["customer_id"].isin(customers_df["customer_id"])
    ]

    for cid in unknown_customers["customer_id"].unique():
        logging.warning(f"Unknown customer id in orders: {cid}")

    # Remove those unknown customer orders from processing
    orders_df = orders_df[
        orders_df["customer_id"].isin(customers_df["customer_id"])
    ]

    # ---------------------------------------------------
    # Aggregate metrics per customer
    # ---------------------------------------------------
    grouped = orders_df.groupby("customer_id").agg(
        total_orders=("order_id", "count"),
        total_spent=("order_amount", "sum")
    ).reset_index()

    grouped["average_order_value"] = (
        grouped["total_spent"] / grouped["total_orders"]
    )

    # Merge with customers to ensure all customers appear
    result = customers_df.merge(grouped, on="customer_id", how="left")

    # Fill missing values for customers with no orders
    result["total_orders"] = result["total_orders"].fillna(0).astype(int)
    result["total_spent"] = result["total_spent"].fillna(0.0)
    result["average_order_value"] = result["average_order_value"].fillna(0.0)

    return result