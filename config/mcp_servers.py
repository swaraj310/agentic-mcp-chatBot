"""
MCP Server Configuration

All MCP server definitions should live here.
This keeps app.py clean and makes it easy to add/remove servers.
"""

SERVERS = {
    "Expense Tracker": {
        "transport": "stdio",
        "command": "uv",
        "args": [
            "run",
            "--with",
            "fastmcp",
            "fastmcp",
            "run",
            "/Users/swaraj/Documents/mcpExpenseTracker/main.py",
        ],
    },

    "manim-server": {
        "transport": "stdio",
        "command": "/Users/swaraj/Documents/mcp/env/bin/python",
        "args": [
            "/Users/swaraj/Documents/mcp/manim-mcp-server/src/manim_server.py"
        ],
        "env": {
            "MANIM_EXECUTABLE": "/Users/swaraj/Documents/mcp/env/bin/manim"
        },
    },
}