from langchain_core.tools import Tool
from langchain_core.documents import Document
from typing import List

from src.ninefin_agent.agent.retriever import get_retriever

# Optional: Format sources into citations
def format_sources(docs: List[Document]) -> str:
    return "\n".join(
        f"[{i+1}]({doc.metadata.get('url', '#')}) - {doc.page_content[:80]}..."
        for i, doc in enumerate(docs)
    )

def run_financial_search(query: str) -> str:
    retriever = get_retriever()
    docs = retriever.invoke(query)
    sources = format_sources(docs)
    return f"Relevant data:\n\n" + "\n".join(doc.page_content for doc in docs) + f"\n\nSources:\n{sources}"

# Define as a LangChain Tool
financial_tool = Tool.from_function(
    func=run_financial_search,
    name="financial_lookup",
    description="Useful for questions about financial metrics, sales, EBITDA, leverage, etc.",
)
