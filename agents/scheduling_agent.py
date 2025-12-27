def scheduling_agent(order_details):
    """
    This agent receives order details from Ordering Agent
    and schedules a delivery time.
    """

    order_id = order_details["order_id"]

    # Mock scheduling logic
    delivery_schedule = {
        "order_id": order_id,
        "delivery_time": "Today at 8:00 PM",
        "status": "Delivery Scheduled"
    }

    return delivery_schedule


# Test this agent directly
if __name__ == "__main__":
    sample_order = {
        "order_id": "ORD001",
        "pizza": "Margherita",
        "status": "Order Placed"
    }

    print(scheduling_agent(sample_order))
