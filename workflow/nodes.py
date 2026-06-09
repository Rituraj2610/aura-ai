import logging

from config.settings import settings, get_llm
from services.mcp_service import mcp_manager
from state.agent_state import AgentState

# Contains the isolated business logic units.
# Nodes should only worry about processing inputs and returning state updates.

logger = logging.getLogger(__name__)

async def financial_analyzer_node(state: AgentState) -> dict:
    """Executes financial ratio analysis using LLM + Discovered tools"""
    logger.info("[Node: Financial Analyzer]: processing...")

    tools = mcp_manager.get_tools()
    model = get_llm().bind_tools(tools)

    response = await model.ainvoke(state["messages"])

    return {"messages": [response]}