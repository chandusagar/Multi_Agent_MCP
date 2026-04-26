from app.services.mongo import orders, tickets

def seed_data():
    if orders.count_documents({}) == 0:
        orders.insert_many([
            {
                "order_id": 1,
                "user_id": 1,
                "status": "Shipped",
                "delivery": "2 days"
            },
            {
                "order_id": 2,
                "user_id": 1,
                "status": "Processing",
                "delivery": "5 days"
            }
        ])

    if tickets.count_documents({}) == 0:
        tickets.insert_many([
            {
                "ticket_id": 1,
                "user_id": 1,
                "issue": "Payment failed",
                "status": "open"
            }
        ])

    print("✅ Seed Data Inserted")