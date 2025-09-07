
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-3.5-turbo",temprature = 0,max_completion_tokens=10)

res = model.invoke("What is machine learning?")

print(res)