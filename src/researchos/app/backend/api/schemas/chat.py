from pydantic import BaseModel,Field
from typing import Optional,Literal 

class ChatRequest(BaseModel):
    input: str  = Field(validation_alias="input") 
    conversation_id: Optional[str] = None
    role: Literal["user", "system"] = "user"  # Defaults to "user" if omitted
    temperature: Optional[float] = 0.7


class ChatResponse(BaseModel):
    input: str = Field(validation_alias="input")
    output: str = Field(validation_alias="response")
    conversation_id: Optional[str] = None
    temperature: Optional[float] = 0.7



    #data contracts