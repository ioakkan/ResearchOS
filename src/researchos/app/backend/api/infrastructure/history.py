from researchos.app.backend.api.schemas.chat  import ChatResponse,ChatRequest
from collections import defaultdict


class History:
    def __init__(self):
       self.history: dict[str, list[dict]] = defaultdict(list)      # conv_id : messages   messages list[dicts]  with keys  role content  

    def add_message(self,message:ChatResponse|ChatRequest):
        
        conversation_id = message.conversation_id
        if isinstance(message,ChatRequest):
         
         self.history[conversation_id].append(
            {
            "role": message.role,
            "content": message.input
             }
          )
        elif isinstance(message, ChatResponse):
             self.history[conversation_id].append(
                 {
                  "role": 'assistant',
                  "content": message.output
                 }
                )

        else:
            raise TypeError("Unsupported message type")


    def get_messages(self,conversation_id):

       return self.history.get(conversation_id)  #return self.history[conversation_id] # returns the list of messages

   #  def delete_messages(self,conversation_id):
   #       return self.history.clear()  #return self.history[conversation_id] # returns the list of messages
   #  def delete_messages

    def get_history(self):
       return self.history