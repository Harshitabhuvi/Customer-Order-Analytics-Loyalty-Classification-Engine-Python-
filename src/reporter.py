import json

def generate_loyalty_report(df, output_path):
    df.to_csv(output_path, index=False)


def generate_summary(df, output_path):
    summary = {
        "total_customers": len(df),
        "active_customers": len(df[df["customer_activity_status"] == "ACTIVE_CUSTOMER"]),
        "inactive_customers": len(df[df["customer_activity_status"] == "INACTIVE_CUSTOMER"]),
        "platinum_customers": len(df[df["loyalty_segment"] == "PLATINUM"]),
        "gold_customers": len(df[df["loyalty_segment"] == "GOLD"]),
        "silver_customers": len(df[df["loyalty_segment"] == "SILVER"]),
        "bronze_customers": len(df[df["loyalty_segment"] == "BRONZE"]),
        "total_revenue": df["total_spent"].sum()
    }

    with open(output_path, "w") as f:
        json.dump(summary, f, indent=4)