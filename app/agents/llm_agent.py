import os
from dotenv import load_dotenv
from openai import OpenAI
import json
from app.mcp.executor import execute_tool
from app.utils.serializer import clean_mongo
# from app.utils.serializer import clean_mongo

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

# ✅ VALID TOOL NAMES
VALID_TOOLS = {
    "get_order_status",
    "get_tickets",
    "create_ticket",
    "search_kb",
    "track_order_api"
}

# ✅ IMPROVED TOOL DEFINITIONS
tools = [
     {
        "type": "function",
        "function": {
            "name": "create_order",
            "description": "Create a new order",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "integer",
                        "description": "Unique order ID"
                    },
                    "user_id": {
                        "type": "integer",
                        "description": "User ID"
                    },
                    "status": {
                        "type": "string",
                        "enum": ["Pending", "Processing", "Shipped", "Delivered"]
                    },
                    "delivery": {
                        "type": "string",
                        "description": "Delivery time estimate"
                    }
                },
                "required": ["user_id", "status"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_order_status",
            "description": "Get order status using order_id",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "integer"}
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_tickets",
            "description": "Get all tickets for a user",
            "parameters": {
                "type": "object",
                "properties": {
                    "user_id": {"type": "integer"}
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_ticket",
            "description": "Create a support ticket",
            "parameters": {
                "type": "object",
                "properties": {
                    "ticket_id": {
                        "type": "integer",
                        "description": "Unique ticket ID"
                    },
                    "user_id": {
                        "type": "integer",
                        "description": "User ID"
                    },
                    "issue": {
                        "type": "string",
                        "description": "Issue description"
                    },
                    "status": {
                        "type": "string",
                        "enum": ["open", "closed", "pending"]
                    }
                },
                "required": ["user_id", "issue"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_kb",
            "description": "Search knowledge base for answers",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string"}
                }
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "track_order_api",
            "description": "Track live order status using external API",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "integer"}
                }
            }
        }
    },
    {
    "type": "function",
    "function": {
        "name": "brave_search",
        "description": "Web search tool",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string"}
            },
            "required": ["query"]
        }
    }
}
]


def llm_agent(user_id, query):

    # ✅ STRICT SYSTEM PROMPT
    system_prompt = """
    You are a strict AI tool-calling system.

    Rules:
    - You MUST call exactly one tool when applicable.
    - You MUST return a valid JSON object for tool arguments.
    - NEVER return incomplete or invalid JSON.
    - NEVER leave brackets unclosed.
    - If unsure, still choose the best matching tool.

    Tool Mapping:
    - Order queries → get_order_status or track_order_api
    - Ticket queries → get_tickets or create_ticket
    - General questions → search_kb

    Argument Rules:
    - Always follow the exact JSON schema of the tool.
    - Do NOT add extra fields.
    - Fill all required fields.
    - Use default values if missing:
        - status: "open" (tickets)
        - status: "Pending" (orders)

    Examples:

    create_ticket:
    {
    "user_id": 1,
    "issue": "Payment failed",
    "status": "open"
    }

    create_order:
    {
    "user_id": 1,
    "status": "Shipped",
    "delivery": "2 days"
    }
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query}
        ],
        tools=tools,
        tool_choice="required"
    )

    msg = response.choices[0].message
    tool_call = msg.tool_calls[0]

    tool_name = tool_call.function.name

    # ✅ FIX WRONG TOOL NAME (LLM mistakes)
    if tool_name not in VALID_TOOLS:
        if tool_name == "created_ticket":
            tool_name = "create_ticket"
        else:
            return {"error": f"Invalid tool: {tool_name}"}

    # ✅ SAFE ARG PARSE
    try:
        args = json.loads(tool_call.function.arguments or "{}")
    except:
        args = {}

    # ✅ STRICT ARG VALIDATION
    if tool_name in ["get_order_status", "track_order_api"]:
        if not isinstance(args.get("order_id"), int):
            args["order_id"] = 1

    if tool_name in ["get_tickets", "create_ticket"]:
        args["user_id"] = user_id

    if tool_name == "create_ticket":
        if not args.get("issue"):
            args["issue"] = query

    if tool_name == "search_kb":
        args["query"] = query

    # ✅ DEBUG LOGS (VERY IMPORTANT)
    print("TOOL:", tool_name)
    print("ARGS:", args)

    # ✅ EXECUTE TOOL
    result = execute_tool(tool_name, args)
    # cleaned = clean_mongo(result)

    return {
        "tool": tool_name,
        "data": result
    }