from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="Pizza API",
    description="Pizza Ordering API",
    version="1.0.0"
)

# Root endpoint (optional but useful)
@app.get("/")
def home():
    return {
        "message": "Pizza API is running. Visit /docs for Swagger UI"
    }

# Endpoint to get pizza menu
@app.get("/menu")
def get_menu():
    return ["Margherita", "Farmhouse", "Paneer Pizza"]

# Endpoint to place pizza order
@app.post("/order")
def place_order(pizza: str):
    return {
        "order_id": "ORD001",
        "pizza": pizza,
        "status": "Order Placed"
    }

# ---------- MCP ENDPOINTS (FOR AI AGENTS) ----------

@app.get("/mcp/menu")
def mcp_menu():
    return get_menu()

@app.post("/mcp/order")
def mcp_order(pizza: str):
    return place_order(pizza)


