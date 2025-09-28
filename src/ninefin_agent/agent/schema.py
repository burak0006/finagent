from typing import Optional
from typing import TypedDict
from pydantic import BaseModel


class QuestionRequest(BaseModel):
    question: str
    session_id: str | None = None


class GraphState(TypedDict):
    messages: list


class ChatRequest(BaseModel):
    session_id: Optional[str] = None
    message: str