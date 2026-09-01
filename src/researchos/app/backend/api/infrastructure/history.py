from researchos.app.backend.api.schemas.chat  import ChatResponse,ChatRequest
from researchos.app.backend.api.models.messages import Message
from collections import defaultdict


class History:
    def __init__(self):
       self.history: dict[str, list[Message]] = defaultdict(list)      # key conv_id :  messages(value)   messages list[dicts]  with keys  role,content  

    def add_message(self,conversation_id,role,content):
        

         self.history[conversation_id].append(
            {
            "role": role,
            "content": content
             }
          )

    def get_messages(self,conversation_id) -> list[Message]:

       return self.history.get(conversation_id,None)  #return self.history[conversation_id] # returns the list of messages


    def delete_messages(self,conversation_id):
         self.history.pop(conversation_id,None)

    def get_history(self):
       return self.history
    
    def delete_history(self):   
      return self.history.clear() 