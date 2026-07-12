from fastmcp import FastMCP
import random
import json

## create fastmcp server

mcp =FastMCP("Simple Calculator Server")

# tools: add two numbers
@mcp.tool
def add(a: float, b: float) -> float:
    """ This tool adds two numbers together. It takes two float inputs and returns their sum.
    Args: 
    a: First number
    b: Second number
    Returns:
    The sum of the two numbers
    """
    return a + b


@mcp.tool
def random_number(min: int, max: int) -> int:
    """ This tool generates a random number between a given range. It takes two integer inputs and returns a random integer within that range.
    Args:
    min: Minimum number
    max: Maximum number
    Returns:
    A random integer between min and max
    """
    return random.randint(min, max)

@mcp.resource("info://server")
def get_server_info():
    """ Get information about this server"""
    info={
        "name": "Simple Calculator Server",
        "description": "A simple calculator server that can perform basic arithmetic operations.",
        "version": "1.0.0",
        "tools": [
            {
                "name": "add",
                "description": "Add two numbers",
                "inputs": [
                    {"name": "a", "type": "float", "description": "First number"},
                    {"name": "b", "type": "float", "description": "Second number"}
                ],
                "outputs": [
                    {"name": "result", "type": "float", "description": "The sum of the two numbers"}
                ]
            },
            {
                "name": "random_number",
                "description": "Generate a random number between a given range",
                "inputs": [
                    {"name": "min", "type": "int", "description": "Minimum number"},
                    {"name": "max", "type": "int", "description": "Maximum number"}
                ],
                "outputs": [
                    {"name": "result", "type": "int", "description": "A random integer between min and max"}
                ]
            }
        ]
        
    }
    return info

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000,
    )