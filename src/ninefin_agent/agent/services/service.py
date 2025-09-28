from src.ninefin_agent.agent.schema import QuestionRequest
from src.ninefin_agent.agent.memory import redis
from src.ninefin_agent.agent.graph import create
from src.ninefin_agent.agent.tools.tool import TOOLS


graph = create(tools = TOOLS)

@redis
async def handle_chat(request: QuestionRequest, chat_history, memory) -> dict:
    result = graph.invoke({
        "question": request.question,
        "chat_history": chat_history,
    })
    memory.add_user_message(request.question)
    memory.add_ai_message(result["answer"])

    return {"answer": result["answer"]}
