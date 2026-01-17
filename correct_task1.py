def calculate_average_order_value(orders):
    total = 0
    count = 0

    for order in orders:
        if order["status"] != "cancelled":
            total += order["amount"]
            count += 1

    return total / count if count > 0 else 0
