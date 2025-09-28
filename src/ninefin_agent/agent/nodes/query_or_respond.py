from src.ninefin_agent.agent.model import llm
from src.ninefin_agent.agent.tools.tool import TOOLS

def query_or_respond_node(state):
    """LLM decides: answer directly or call a tool."""
    llm_with_tools = llm.bind_tools(TOOLS)
    response = llm_with_tools.invoke(state["messages"])
    return {"messages": [response]}
