from fastapi import APIRouter ,Depends
from researchos.app.backend.api.services.research_service import  ResearchService
from researchos.app.backend.api.dependecies import get_research_service
from researchos.app.backend.api.schemas.chat import ChatRequest,ChatResponse


router = APIRouter()
@router.post("/research",response_model=ChatResponse) # add chatrequest-user input query for search?
async def research(
    request: ChatRequest,
    research_service: ResearchService = Depends(get_research_service)
    ):
        response = await  research_service.research(request=request)
        return response