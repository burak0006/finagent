from langchain_community.chat_message_histories import RedisChatMessageHistory
from langchain_core.messages import HumanMessage, AIMessage
from typing import Callable, Awaitable, Any
from functools import wraps

from src.ninefin_agent.agent.config import get_settings

settings = get_settings()


def redis(func: Callable[..., Awaitable[Any]]):
    @wraps(func)
    async def process(request, *args, **kwargs):
        session_id = request.session_id or "default"

        history = RedisChatMessageHistory(
            session_id=session_id,
            url=settings.redis_url)

        chat_history = []
        for msg in history.messages:
            if isinstance(msg, HumanMessage):
                chat_history.append(msg)
            elif isinstance(msg, AIMessage):
                chat_history.append(msg)

        # We are injecting memory into the function
        result = await func(
            request=request,
            chat_history=chat_history,
            memory=history,
            *args,
            **kwargs
        )

        return result
    return process
