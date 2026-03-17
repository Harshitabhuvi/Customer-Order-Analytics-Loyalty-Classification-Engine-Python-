def classify_loyalty(total_spent):
    if total_spent >= 10000:
        return "PLATINUM"
    elif total_spent >= 5000:
        return "GOLD"
    elif total_spent >= 1000:
        return "SILVER"
    return "BRONZE"


def determine_activity_status(customer_status, total_orders):
    if customer_status == "INACTIVE":
        return "INACTIVE_CUSTOMER"
    if customer_status == "ACTIVE" and total_orders == 0:
        return "INACTIVE_CUSTOMER"
    return "ACTIVE_CUSTOMER"