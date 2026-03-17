import logging
from loader import load_customers, load_orders
from order_processor import process_orders
from loyalty_engine import classify_loyalty, determine_activity_status
from reporter import generate_loyalty_report, generate_summary

logging.basicConfig(
    filename="logs/analytics.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    customers = load_customers("data/customers.csv")
    orders = load_orders("data/orders.csv")

    processed = process_orders(orders, customers)

    processed["loyalty_segment"] = processed["total_spent"].apply(classify_loyalty)
    processed["customer_activity_status"] = processed.apply(
        lambda row: determine_activity_status(row["status"], row["total_orders"]),
        axis=1
    )

    generate_loyalty_report(processed, "customer_loyalty_report.csv")
    generate_summary(processed, "analytics_summary.json")

    logging.info("Analytics processing completed successfully")

if __name__ == "__main__":
    main()