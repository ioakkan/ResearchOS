from fastapi import APIRouter,Depends
from  researchos.app.backend.api.services.conversation_service import ConveresationService
from researchos.app.backend.api.schemas.conversations import Conversation
from researchos.app.backend.api.dependecies import get_conversation_service

router = APIRouter()

@router.get("/conversations")   #sidebar  content
async def load_conversations(
    conversation_service: ConveresationService = Depends(get_conversation_service)
):

    conversations_sidebar = conversation_service.load_conversations()
    return conversations_sidebar # returning the last messages of each conversation for sidebar content


@router.get("/get_conversation/{conversation_id}")
async def get_conversation(
    conversation_id: str,
    conversation_service: ConveresationService = Depends(get_conversation_service)
):

    conversation = conversation_service.get_conversation(conversation_id) 
    return  conversation


@router.delete("/get_conversation/{conversation_id}")
async def delete_conversation(
    conversation_id: str,
    conversation_service: ConveresationService = Depends(get_conversation_service)
):

    conversation = conversation_service.delete_conversation(conversation_id) 
    # return  conversation