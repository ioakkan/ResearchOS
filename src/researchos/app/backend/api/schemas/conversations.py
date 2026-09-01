from researchos.app.backend.api.models.messages import Message
from  pydantic import BaseModel

class Conversation(BaseModel):
    conversation_id: str
    messages: list[Message] #  keys role,content