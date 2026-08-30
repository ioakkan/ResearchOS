
import  httpx
from researchos.app.backend.api.models.source import Source

class SearchClient:

    def __init__(self,api_key): 
        # self.client  
        self.api_key = api_key
    
    async def search(self, query: str) -> list[Source] :

        async with httpx.AsyncClient() as client:

            response = await client.post(
                f"https://api.tavily.com/search",

                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                },

                json={
                    "query": query,
                },

                timeout=30,
            )
            
            response.raise_for_status()
            response_data =  response.json()["results"]  
            sources= []
            for result in response_data:
             sources.append(
                 Source(
                 title = result["title"],
                 url = result["url"],
                 content= result["content"],
                 score= result["score"]
                 )
             )

            return sources
    
#     # import requests request is sychronus
#     async def search(self, query):
#         response = requests.post(
#             url="https://api.tavily.com/search",
#             headers= {          # metadata for  http request
#                 "Authorization":f"Bearer {self.api_key}",
#                 "Content-type": "application/json"
#             },
#             json={
#                 "query":query
#             },
#             timeout=30
#             #params = {} -> here we can add parameters to the url  like /search?q=retrieval+augmented+generation
#         )   
#         response.raise_for_status() #Instead of silently continuing, raise_for_status() raises an HTTP exception.
#         return response.json() # turns the JSON response into normal Python objects. #requests.Response ->python object 

