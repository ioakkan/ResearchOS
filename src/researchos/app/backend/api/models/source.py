from pydantic import BaseModel

class Source(BaseModel):
    title: str
    url: str
    content: str | None = None
    score: float | None = None



# from dataclasses import dataclass

# @dataclass
# class Source:
#     title: str
#     url: str
#     content: str | None = None
#     score: float | None = None


# class Source:
#     def __init__(self,title,url,content,score):
#         self.title  = title  # can we use annotations here?  li
#         self.url = url 
#         self.content = content
#         self.score = score