from mcp.server.fastmcp import FastMCP
# Initialize FastMCP server
mcp = FastMCP("Calculator Server")
# Add tools for basic arithmetic
@mcp.tool(description="Add two numbers")
def add(a: float, b: float) -> float:
    return a + b
@mcp.tool(description="Subtract two numbers")
def subtract(a: float, b: float) -> float:
    return a - b
@mcp.tool(description="Multiply two numbers")
def multiply(a: float, b: float) -> float:
    return a * b
@mcp.tool(description="Divide two numbers")
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
if __name__ == "__main__":
    mcp.run(transport="stdio")