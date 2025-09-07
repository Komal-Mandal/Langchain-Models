
from langchain_openai import OpenAI
from  dotenv import load_dotenv

load_dotenv()

llm = openAI(model= "gpt-3.5-turbo", )

response = llm.invoke("what is machine learning???")

print(response)
