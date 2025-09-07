
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()
api_token = os.getenv("Huggingface_token_key")

llm = HuggingFaceEndpoint (
    repo_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task = "text-generation",
    model_kwargs={"api_token": api_token},
)

model = ChatHuggingFace(llm = llm)

res = model.invoke("What is machine learning?")
print(res)