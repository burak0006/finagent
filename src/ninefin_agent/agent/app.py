from fastapi import FastAPI
from src.ninefin_agent.agent.routes.chat import router as chat_router

app = FastAPI()

# Add route
app.include_router(chat_router)
