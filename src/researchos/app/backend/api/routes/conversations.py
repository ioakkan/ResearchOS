from fastapi import APIRouter,Depends
from  researchos.app.backend.api.services.conversation_service import ConveresationService
from researchos.app.backend.api.dependecies import get_conversation_service

router = APIRouter()

@router.get("/conversations")  
async def get_conversations(
    conversation_service: ConveresationService = Depends(get_conversation_service)
):

    response = conversation_service.load_conversations()
    return response

