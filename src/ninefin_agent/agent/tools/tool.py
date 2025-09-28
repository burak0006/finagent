from langchain_community.agent_toolkits import create_json_agent
from langchain_core.tools import Tool

from src.ninefin_agent.agent.tools.\
    structured_query_tool import (json_toolkit)
from src.ninefin_agent.agent.model import llm

json_agent_executor = create_json_agent(
    llm=llm, toolkit=json_toolkit, verbose=True)

json_executor_tool = Tool.from_function(
    name="json_agent_executor",
    description="financial queries",
    func=lambda query: json_agent_executor.run(query),
)

TOOLS = [json_executor_tool]


# # Textual RAG tool
# docs_retriever = get_retriever()
#
# @tool
# def rag_tool(query: str) -> str:
#     """Search company financial context for a given query."""
#     results = docs_retriever.invoke(query)
#     return "\n\n".join([doc.page_content for doc in results])