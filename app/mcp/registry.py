from app.mcp.tools.mongo_tools import (
    get_order_status,
    get_tickets,
    create_ticket,
    update_ticket
)
from app.mcp.tools.rag_tool import search_kb
from app.services.external_api import track_order_api

tool_registry = {
    "get_order_status": get_order_status,
    "get_tickets": get_tickets,
    "create_ticket": create_ticket,
    "update_ticket": update_ticket,
    "search_kb": search_kb,
    "track_order_api": track_order_api
}