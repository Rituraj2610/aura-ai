import logging

from config.settings import settings, get_llm
from services.mcp_service import mcp_manager
from state.agent_state import AgentState

# Contains the isolated business logic units.
# Nodes should only worry about processing inputs and returning state updates.

logger = logging.getLogger(__name__)

# The dedicated worker node executing financial ratio analysis
async def financial_analyzer_node(state: AgentState) -> dict:
    """Executes financial ratio analysis using LLM + Discovered tools"""
    logger.info("[Node: Financial Analyzer]: processing...")

    tools = mcp_manager.get_tools()
    model = get_llm().bind_tools(tools)

    # Feeds the current conversation state messages directly into the model
    response = await model.ainvoke(state["messages"])

    # Returns the update instructions to push back into the central state machine
    return {"messages": [response]}