from fastmcp import FastMCP
import random


mcp = FastMCP("Simple Calculator Server", "1.0.0")

@mcp.tool()
async def add(a:int , b:int) -> int:
    """Adds two numbers together."""
    return a + b

@mcp.tool()
async def subtract(a:int , b:int) -> int:
    """Subtracts the second number from the first."""
    return a - b

@mcp.tool()
async def multiply(a:int , b:int) -> int:
    """Multiplies two numbers together."""
    return a * b

@mcp.tool()
def divide(a:int , b:int) -> float:
    """Divides the first number by the second."""
    if b == 0:
        raise ValueError("The second number cannot be zero.")
    return a / b

@mcp.tool()
async def random_number(min: int, max: int) -> int:
    """Generates a random number between min and max."""
    return random.randint(min, max)

@mcp.resource("server:///info",mime_type="application/json")
async def get_info():
    return {"name": "Simple Calculator Server", "version": "1.0.0", "description": "A simple calculator server that can perform basic arithmetic operations."}

if __name__ == "__main__":
   mcp.run(transport="http", host="0.0.0.0", port=8000)
