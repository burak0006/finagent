from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.graph import MessagesState, StateGraph, END
from langchain_core.runnables import Runnable
from langchain_core.messages import HumanMessage

from src.ninefin_agent.agent.nodes.query_or_respond import query_or_respond_node
from src.ninefin_agent.agent.nodes.generate import generate_node
from src.ninefin_agent.agent.tools.tool import TOOLS


def create(tool) -> Runnable:
    graph = StateGraph(state_schema=MessagesState)

    graph.add_node("query_or_respond", query_or_respond_node)
    graph.add_node("tools", ToolNode(tools=tool))
    graph.add_node("generate", generate_node)

    graph.set_entry_point("query_or_respond")

    graph.add_conditional_edges(
        "query_or_respond",
        tools_condition,
        {END: END, "tools": "tools"},
    )

    graph.add_edge("tools", "generate")
    graph.add_edge("generate", END)

    return graph.compile()



if __name__ == "__main__":
    compiled_graph = create(TOOLS)
    result = compiled_graph.invoke({
        "messages": [HumanMessage(content="What's the latest revenue for Tronox?")]
    })
    final_response = result["messages"][-1].pretty_print()
