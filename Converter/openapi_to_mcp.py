import json
import os

def convert_openapi_to_mcp():
    """
    Reads OpenAPI JSON and converts each API endpoint
    into MCP-style tool definitions
    """

    # Get the absolute path of the current file
    current_dir = os.path.dirname(__file__)

    # Build correct path to OpenAPI file
    openapi_path = os.path.join(current_dir, "..", "openapi", "pizza_openapi.json")

    # Load OpenAPI JSON
    with open(openapi_path, "r") as f:
        openapi_data = json.load(f)

    mcp_tools = []

    for path, methods in openapi_data["paths"].items():
        for method, details in methods.items():
            tool = {
                "tool_name": f"{method}_{path.replace('/', '_')}",
                "description": details.get("summary", "No description"),
                "endpoint": path,
                "http_method": method.upper()
            }
            mcp_tools.append(tool)

    return mcp_tools


if __name__ == "__main__":
    tools = convert_openapi_to_mcp()
    for tool in tools:
        print(tool)