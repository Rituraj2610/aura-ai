from typing_extensions import TypedDict, Annotated
from langgraph.graph.message import add_messages

# This class acts as the shared database memory shared across our entire AI worker loop
class AgentState(TypedDict):
    """Enterprise-wide shared state for the underwriting workflow."""
    # Appends new conversation history lines cleanly without overwriting older records
    messages: Annotated[list, add_messages]
    # Tracks the calculated financial stability metric returned from the Java service
    dscr: float
    # Stores the final systemic credit assessment risk result string
    risk_tier: str
