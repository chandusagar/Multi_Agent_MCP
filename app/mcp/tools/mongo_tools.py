from app.services.mongo import orders, tickets
import uuid
from bson import ObjectId


# ✅ COMMON SERIALIZER (SAFE)
def clean_doc(doc):
    if not doc:
        return None

    return {
        key: (str(value) if isinstance(value, ObjectId) else value)
        for key, value in doc.items()
        if key != "_id"   # remove _id completely
    }


def clean_list(docs):
    return [clean_doc(doc) for doc in docs]


# 🔥 1. GET ORDER STATUS
def get_order_status(args):
    order_id = args.get("order_id")

    if not isinstance(order_id, int):
        return {"error": "Invalid order_id"}

    order = orders.find_one({"order_id": order_id})

    if not order:
        return {"error": "Order not found"}

    return clean_doc(order)


# 🔥 2. GET TICKETS
def get_tickets(args):
    user_id = args.get("user_id")

    if not isinstance(user_id, int):
        return {"error": "Invalid user_id"}

    data = tickets.find({"user_id": user_id})

    return clean_list(data)


# 🔥 3. CREATE TICKET (DYNAMIC)
def create_ticket(args):
    user_id = args.get("user_id")
    issue = args.get("issue")

    if not user_id or not issue:
        return {"error": "Missing user_id or issue"}

    ticket = {
        "ticket_id": str(uuid.uuid4()),
        "user_id": user_id,
        "issue": issue,
        "status": "open"
    }

    tickets.insert_one(ticket)

    return ticket 


# 🔥 4. OPTIONAL: UPDATE TICKET STATUS (REAL WORLD)
def update_ticket(args):
    ticket_id = args.get("ticket_id")
    status = args.get("status")

    if not ticket_id or not status:
        return {"error": "Missing ticket_id or status"}

    result = tickets.update_one(
        {"ticket_id": ticket_id},
        {"$set": {"status": status}}
    )

    if result.modified_count == 0:
        return {"error": "Ticket not found or not updated"}

    return {"message": "Ticket updated successfully"}