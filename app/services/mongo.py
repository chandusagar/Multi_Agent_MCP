from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["mcpai"]

orders = db["orders"]
tickets = db["tickets"]

# ✅ Index (important for performance)
orders.create_index("order_id")
tickets.create_index("user_id")