from researchos.app.backend.api.infrastructure.history import History
from researchos.app.backend.api.llm.llm_factory import LLMFactory
from researchos.app.backend.api.services.chat_service import ChatService
from researchos.app.backend.api.services.conversation_service import ConveresationService
from researchos.app.backend.api.services.research_service import ResearchService
from researchos.app.backend.api.clients.search_client import SearchClient
from dotenv import load_dotenv
import os 

load_dotenv()
_factory = LLMFactory()
SHARED_LLM = _factory.get_llm()
SHARED_HISTORY = History()
SHARED_CLIENT = SearchClient(os.getenv("TAVILY_KEY"))


 # Providers-dependecies  A dependency function can inspect headers, query params, or user settings per request!

def get_chat_service() -> ChatService:
    return ChatService(llm=SHARED_LLM,history=SHARED_HISTORY)

def get_conversation_service() -> ConveresationService:
    return ConveresationService(history=SHARED_HISTORY)

def get_research_service() -> ResearchService:
    return ResearchService(search_client=SHARED_CLIENT,llm=SHARED_LLM,history=SHARED_HISTORY) #,