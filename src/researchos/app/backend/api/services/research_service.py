from researchos.app.backend.api.clients.search_client import SearchClient
from researchos.app.backend.api.models.source import Source
from researchos.app.backend.api.schemas.chat  import ChatResponse,ChatRequest
from researchos.app.backend.api.models.messages import Message
from researchos.app.backend.api.infrastructure.history import History

import uuid

class ResearchService():
    def __init__(self,search_client:SearchClient,llm,history:History ): 
     self.search_client = search_client
     self.llm = llm
     self.history = history
    
    async def research(self,request:ChatRequest) -> ChatResponse:
         
         # Create an ID if this is a new conversation
         request.conversation_id = request.conversation_id if request.conversation_id else  f"conv_{uuid.uuid4().hex[:12]}"


        # saving user request to llm in history 
         self.history.add_message(
                 conversation_id=request.conversation_id,
                 role=request.role,
                 content = request.input
                ) 
        # Retrieve all messages in current conversaton
         session = self.history.get_messages(
                 conversation_id=request.conversation_id
                ) 
      
        
         # Finding sources and  content for user prompt (research)
         sources =  await self.search_client.search(request.input)

         # Format  LLM Structure output
         prompt = self.build_prompt(query=request.input,sources=sources,history=session)

         # Getting LLM response
         response = await self.llm.ainvoke(prompt)

        # saving user request to llm in history 
         self.history.add_message(
             conversation_id=request.conversation_id,
             role='assistant',
             content = response.content
            )  
         # Returning the response item  
         return ChatResponse(
             response = response.content,
             conversation_id = request.conversation_id
         ) 

    def build_prompt(
        self,
        query: str,
        history: list[Message],
        sources: list[Source],
    ) -> str:

        sources_text = ""

        for i, source in enumerate(sources, start=1):
            sources_text += f"""
                SOURCE {i}
                Title: {source.title}
                URL: {source.url}
                Content:
                {source.content}
                """

        return f"""
            You are ResearchOS, an AI research assistant.

            Your task is to answer the user's research question
            using the provided sources. Show me and mention the sources at the end (you can give some urls too)

            RESEARCH QUESTION:
            {query}

            CONVERSATION CONTEXT:
            {history}

            SOURCES:
            {sources_text} 

           

            Instructions:

            1. Base factual claims on the provided sources.
            2. Do not invent information that is not supported by the sources.
            3. Synthesize information across sources when appropriate.
            4. If the sources do not contain enough information to answer
            the question, clearly state that.
            5. Cite sources using their source number.
            6. Return your answer using the requested structured format.
            """ 

