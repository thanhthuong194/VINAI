import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
llm = ChatOpenAI(
    base_url="https://models.inference.ai.azure.com/",
    model="gpt-4o-mini",
    api_key=os.getenv("API_KEY")
)
print(llm.invoke("Xin chào?").content)