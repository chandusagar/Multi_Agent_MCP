# mcp/tools/api_tool.py

from app.services.external_api import track_order_api

api_tool = {
    "name": "track_order_api",
    "execute": lambda args: track_order_api(args["order_id"])
}