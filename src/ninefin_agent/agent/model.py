from src.ninefin_agent.agent.config import settings
from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    api_key=settings.openai_api_key,
    model=settings.model,
    temperature=0,
)