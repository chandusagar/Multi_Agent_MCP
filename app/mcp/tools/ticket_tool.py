# mcp/tools/ticket_tool.py

from app.services.mongo import tickets

def get_tickets(args):
    return list(tickets.find({"user_id": args["user_id"]}, {"_id": 0}))

def create_ticket(args):
    tickets.insert_one({
        "user_id": args["user_id"],
        "issue": args["issue"],
        "status": "open"
    })
    return {"message": "Ticket created"}

ticket_tools = [
    {"name": "get_tickets", "execute": get_tickets},
    {"name": "create_ticket", "execute": create_ticket}
]