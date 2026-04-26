from app.mcp.registry import tool_registry

def execute_tool(name, args):
    if name not in tool_registry:
        return {"error": f"Tool {name} not found"}

    try:
        result = tool_registry[name](args)
        return result
    except Exception as e:
        return {"error": str(e)}