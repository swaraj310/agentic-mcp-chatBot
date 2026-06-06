"""
MCP Service

Responsible for:
- Connecting to MCP servers
- Loading tools
- Providing tool lookup
"""

from langchain_mcp_adapters.client import MultiServerMCPClient


class MCPService:

    def __init__(self, servers: dict):
        self.servers = servers
        self.client = MultiServerMCPClient(servers)

        self.tools = []
        self.tool_by_name = {}

    async def load_tools(self):
        """
        Load all tools from configured MCP servers.
        """

        self.tools = await self.client.get_tools()

        self.tool_by_name = {
            tool.name: tool
            for tool in self.tools
        }

        return self.tools

    def get_tools(self):
        """
        Return loaded tools.
        """

        return self.tools

    def get_tool_names(self):
        """
        Return tool names for sidebar display.
        """

        return [
            tool.name
            for tool in self.tools
        ]

    def get_tool(self, name):
        """
        Find tool by name.
        """

        return self.tool_by_name.get(name)

    def tool_count(self):
        """
        Number of loaded tools.
        """

        return len(self.tools)