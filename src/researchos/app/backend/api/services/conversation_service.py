from researchos.app.backend.api.schemas.conversations import Conversation
from researchos.app.backend.api.infrastructure.history import History
from typing import Any

class ConveresationService:
    def __init__(self,history: History): 

        self.history = history  

    def load_conversations(self) -> list[Conversation]:  #list[dict[str, Any]]:
       
       conversations = []
       history = self.history.get_history()  

       for id,conversation in history.items(): 
            # if not messages:
            # continue
           conversations.append(
               Conversation(
               conversation_id= id,
               messages= [conversation[-1]]  #list[dict]  keys :role/content
               )
           )
       return conversations

    def get_conversation(self,conversation_id) -> Conversation:

        # history = self.history.get_history() # dict[str, list[Message]]
        # messages = history.get(conversation_id,None)
        return Conversation(
                conversation_id=conversation_id,
                messages=self.history.get_messages(conversation_id)         
                )
        
