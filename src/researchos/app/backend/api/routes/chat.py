from fastapi import APIRouter,Depends
from researchos.app.backend.api.schemas.chat import ChatRequest,ChatResponse
from researchos.app.backend.api.services.chat_service import ChatService
from researchos.app.backend.api.dependecies import get_chat_service

router = APIRouter()

@router.post("/chat",response_model=ChatResponse)   #fastapi makes sure the returned item from chat function  matches the response model schema
async def chat(
    request: ChatRequest,
    chat_service: ChatService = Depends(get_chat_service)
               ):

    response = await  chat_service.generate(request)
    return response


