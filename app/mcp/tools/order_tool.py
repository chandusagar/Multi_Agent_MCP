# mcp/tools/order_tool.py

from app.services.mongo import orders

def get_order_status(args):
    order = orders.find_one({"order_id": args["order_id"]}, {"_id": 0})
    return order or {"error": "Order not found"}

order_tool = {
    "name": "get_order_status",
    "execute": get_order_status
}