import requests
from scheduling_agent import scheduling_agent

# MCP server base URL
MCP_SERVER = "http://127.0.0.1:8000/mcp"

def ordering_agent(user_text):
    """
    Agent 1: Takes user input, places pizza order using MCP server
    """

    # Simple intent detection
    if "margherita" in user_text.lower():
        pizza = "Margherita"
    else:
        pizza = "Farmhouse"

    # Call MCP order endpoint
    response = requests.post(
        f"{MCP_SERVER}/order",
        params={"pizza": pizza}
    )

    return response.json()


# ---------------- MAIN FLOW ----------------
if __name__ == "__main__":
    # Step 1: Place order
    order_result = ordering_agent("I want a Margherita pizza")
    print("Order Result:", order_result)

    # Step 2: Send order details to Scheduling Agent
    delivery_result = scheduling_agent(order_result)
    print("Delivery Result:", delivery_result)
