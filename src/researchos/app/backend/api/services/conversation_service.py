from researchos.app.backend.api.schemas.chat  import ChatResponse,ChatRequest
from typing import Any

class ConveresationService:
    def __init__(self,history: dict[str, list[dict]]):

        self.history = history  

    def load_conversations(self) -> list[dict[str, Any]]:
       
       conversations = []
       history = self.history.get_history()

       for id,conversation in history.items(): 
           conversations.append(
             {
               "conversation_id": id,
               "messages" : conversation   #list[dict]  keys :role/content
             }
           )
       return conversations

          

  # def get_conversation(self,conversation_id) -> dict:

    #     history = self.history.get_history()

    #     # return {
    #     #         "conversation_id":conversation_id,
    #     #          "messages": history.get(conversation_id,'none')            
    #     #         }
        
