import os
from langchain_groq import ChatGroq

llm = ChatGroq(
    groq_api_key=os.environ.get("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile"
)

response = llm.invoke("Ek joke suna")
print(response.content)