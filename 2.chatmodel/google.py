
from langchain_google_genai import ChatGoogleGemini
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGemini(model="gemini-1.5-pro",temperature=0,max_completion_tokens=10)

res = model.invoke("What is machine learning?")

print(res)

