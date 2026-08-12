from fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Calculator MCP Server")


# Add tool
@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# Subtract tool
@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first number."""
    return a - b
    
@mcp.tool()
def multiply(a: float, b: float) -> float:
    """multiply the second number from the first number."""
    return a * b


# Start MCP server
if __name__ == "__main__":
    mcp.run()