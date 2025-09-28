from src.ninefin_agent.agent.services.service import handle_chat
from src.ninefin_agent.agent.schema import QuestionRequest

from fastapi import APIRouter

router = APIRouter()

@router.post("/chat")
async def chatbot(request: QuestionRequest):
    return await handle_chat(request)