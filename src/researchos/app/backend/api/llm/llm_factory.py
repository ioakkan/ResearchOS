from langchain_openai import ChatOpenAI
import os
from typing import Optional

class LLMFactory:

    def __init__(
        self,
        local_llm: bool = False,
        api_key: Optional[str] = None,
        temperature: float = 0.5,
    ):
        self.temperature = temperature

        if local_llm:
            # Local setup (e.g., Ollama, vLLM, or LocalAI)
            self.api_key = api_key or "not-needed"
            self.base_url = os.getenv(
                "LOCAL_ENDPOINT", "http://localhost:4000/v1"
            )
            self.model = os.getenv("LOCAL_MODEL", "llama3")
        else:
            # Cloud API setup (e.g., Groq, OpenAI)
            self.api_key = api_key or os.getenv("GROQ_API_KEY")
            self.base_url = os.getenv(
                "GROQ_ENDPOINT", "https://api.groq.com/openai/v1"
            )
            self.model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

            if not self.api_key:
                raise ValueError("API Key was not provided or set in .env")

    def get_llm(self) -> ChatOpenAI:
        """Returns the configured ChatOpenAI client instance."""
        return ChatOpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            model=self.model,
            temperature=self.temperature,
        )


# from langchain_groq import ChatGroq

# model = ChatGroq(
#     model="llama-3.3-70b-versatile",
#     api_key=GROQ_API_KEY
# )

# response = client.chat.completions.create(
#     model="llama-3.3-70b-versatile",
#     messages=[
#         {
#             "role": "system",
#             "content": "You are a Python teacher."
#         },
#         {
#             "role": "user",
#             "content": "Explain decorators."
#         }
#     ]
# )

# response = client.chat.completions.create(