from researchos.app.backend.api.clients.search_client import SearchClient
from researchos.app.backend.api.models.source import Source



class ResearchService():
    def __init__(self,search_client:SearchClient,llm ):
     self.search_client = search_client
     self.llm = llm
    
    async def research(self,query):
        # Create an ID if this is a new conversation
        #  request.conversation_id =  request.conversation_id if request.conversation_id else  f"conv_{uuid.uuid4().hex[:12]}"
         sources =  await self.search_client.search(query)

         prompt = self.build_prompt(query=query,sources=sources)
         response = await self.llm.ainvoke(prompt)
         return response.content

    def build_prompt(
        self,
        query: str,
        # history: History,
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


 # CONVERSATION CONTEXT:
        # {history}