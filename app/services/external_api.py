def track_order_api(args):
    return {
        "order_id": args["order_id"],
        "status": "In Transit",
        "location": "Hyderabad Hub"
    }