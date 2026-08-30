from fastapi import FastAPI 
from src.researchos.app.backend.api.routes.chat import router  as chat_router
from src.researchos.app.backend.api.routes.documents import router  as documents_router
from src.researchos.app.backend.api.routes.conversations import router  as conversations_router
from src.researchos.app.backend.api.routes.research import router  as research_router
from dotenv import load_dotenv
from researchos.app.backend.api.llm.llm_factory import LLMFactory

from researchos.app.backend.api.infrastructure.history import History

import os

# uv run uvicorn researchos.app.backend.api.main:app --reload
# uv run python -m uvicorn researchos.app.backend.api.main:app --reload


app = FastAPI()



app.include_router(chat_router)
app.include_router(documents_router)
app.include_router(conversations_router)
app.include_router(research_router)



@app.get("/")
async def root(): #add async
    return {"message": "ResearchOS API is running"}