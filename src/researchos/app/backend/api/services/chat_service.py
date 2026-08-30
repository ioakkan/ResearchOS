from researchos.app.backend.api.schemas.chat  import ChatResponse,ChatRequest
import uuid


class ChatService:
   def __init__(self,llm,history): 
      
      self.llm = llm
      self.history = history
 
   async def  generate(self,request:ChatRequest) -> ChatResponse:
    
    # Create an ID if this is a new conversation
    request.conversation_id =  request.conversation_id if request.conversation_id else  f"conv_{uuid.uuid4().hex[:12]}"

    # saving user request to llm in history 
    self.history.add_message(request)

    # Retrieving chat conversation
    messages = self.history.get_messages(request.conversation_id)
    
    # Calling the llm to give away response
    response = await self.llm.ainvoke(messages)
    
    # Saving llm response in history
    self.history.add_message(
       ChatResponse ( 
       input=request.input,
       conversation_id=request.conversation_id ,
       response=response.content
       )
      )
    
    # Return the llm response to the API ENDPOINT
    return ChatResponse(
      input = request.input,
      conversation_id=request.conversation_id,
      response = response.content)
   














# async def stream(self, request: ChatRequest):

#     conv_id = (
#         request.conversation_id
#         or f"conv_{uuid.uuid4().hex[:12]}"
#     )

#     # Save user message
#     self.history.add_message(
#         ChatRequest(
#             input=request.input,
#             conversation_id=conv_id,
#         )
#     )

#     # Get conversation history
#     messages = self.history.get_messages(
#         conv_id
#     )

#     # Accumulate the complete assistant response
#     full_response = ""

#     # Stream from LLM
#     async for chunk in self.llm.astream(messages):

#         content = chunk.content

#         if content:
#             full_response += content
#             yield content

#     # Save complete assistant response
#     self.history.add_message(
#         ChatResponse(
#             input=request.input,
#             conversation_id=conv_id,
#             response=full_response,
#         )
#     )