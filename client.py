from mcp.client.fastmcp import FastMCPClient

# Connect to the local server (stdio transport)
client = FastMCPClient(transport="stdio")

print("Connected to Calculator MCP Server!")
print("Type 'exit' or 'quit' to stop.\n")

while True:
    expr = input("Enter calculation (e.g., add 2 3): ").strip()
    if expr.lower() in ("exit", "quit"):
        print("Exiting client.")
        break

    # Split the input into tool name and arguments
    parts = expr.split()
    if len(parts) < 3:
        print("Invalid input. Format: <tool> <arg1> <arg2>")
        continue

    tool_name = parts[0]          # add, subtract, multiply, divide
    try:
        arg1 = float(parts[1])
        arg2 = float(parts[2])
    except ValueError:
        print("Arguments must be numbers.")
        continue

    # Call the tool on the server
    try:
        if tool_name not in ("add", "subtract", "multiply", "divide"):
            print("Unknown tool. Use add, subtract, multiply, divide.")
            continue
        result = getattr(client, tool_name)(arg1, arg2)
        print("Result:", result)
    except Exception as e:
        print("Error:", e)