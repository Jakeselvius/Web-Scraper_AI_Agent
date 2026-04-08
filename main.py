from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv() # reads the .env file that holds the API keys

#Set up our LLM: Using Gemini 2.5 flash because it is free
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
response = llm.invoke("Testing this API")
print(response)