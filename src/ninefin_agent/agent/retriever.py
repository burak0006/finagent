from langchain.embeddings.openai import OpenAIEmbeddings
from langchain_community.vectorstores import Qdrant
from langchain_core.retrievers import RetrieverLike
from qdrant_client import QdrantClient
from langchain.agents import Tool
from dotenv import load_dotenv
import os

load_dotenv()

QDRANT_COLLECTION = os.getenv("QDRANT_COLLECTION")
QDRANT_HOST = os.getenv("QDRANT_HOST")
QDRANT_PORT = os.getenv("QDRANT_PORT")



def get_retriever() -> RetrieverLike:
    client = QdrantClient(url=QDRANT_HOST, port=QDRANT_PORT)

    vectorstore = Qdrant(
        client=client,
        collection_name=QDRANT_COLLECTION,
        embeddings=OpenAIEmbeddings(),
    )

    retr = vectorstore.as_retriever(
        search_kwargs={
            "k": 5,
            "filter": {}  # Metadata filtering can be added
        }
    )

    return Tool.from_function(
        name="financial_retriever",
        func=lambda q: "\n\n".join([doc.page_content for doc in retr.invoke(q)]),
        description="Answers financial questions using internal company data."
    )