
from langgraph.graph import StateGraph, START, END

from state.agent_state import AgentState
from workflow.nodes import financial_analyzer_node


def compile_underwriting_workflow():
    """Assembles and compiles langgraph workflow layout"""

    # Binds our customized memory structure state framework to the compiler blueprint (Initialize Graph with state schema)
    workflow = StateGraph(AgentState)

    # Adds our processing node to the active cluster mapping list (Register Nodes)
    workflow.add_node("FinancialAnalyzer", financial_analyzer_node())
    # Sets the direct initialization pathway link pointing to our node
    workflow.add_edge(START, financial_analyzer_node)
    # Loops back out to the final processing completion boundary exit point
    workflow.add_edge(financial_analyzer_node, END)

    # Generates a runnable engine application bundle instance (Compile into an executable application)
    return workflow.compile()