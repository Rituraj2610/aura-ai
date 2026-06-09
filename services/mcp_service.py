import logging

from langchain_mcp_adapters.client import MultiServerMCPClient

from config.settings import settings

logger = logging.getLogger(__name__)

# Manages the lifecycle of connections to external services via the Model Context Protocol (MCP).
class MCPServiceManager:
    def __init__(self):
        # Pass server definitions directly into the constructor dictionary mapping
        self.client = MultiServerMCPClient(connections=settings.mcp_config)
        self._tools = []

    async def initialize_tools(self):
        """Discovers and caches tools from Java MCP server."""
        try:
            logger.info("Connecting to Java API Gateway...")
            # Points directly to our Java Gateway routing layer which transparently maps to port 8081
            # await self.client.connect_to_server(
            #     "credit-client",
            #     url = settings.MCP_CREDIT_SERVICE_URL,
            #     transport="http"
            # )
            # Automatically extracts all Java methods annotated with @McpTool as clean objects
            self._tools = await self.client.get_tools()
            logger.info(f"Discovered {len(self._tools)} tools from Credit Microservice.")
        except Exception as e:
            logger.error(f"Failed to initialize MCP tools: {str(e)}")
            raise e

    def get_tools(self):
        return self._tools

# Singleton instance for application-wide use
mcp_manager = MCPServiceManager()