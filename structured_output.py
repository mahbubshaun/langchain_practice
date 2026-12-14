from dotenv import load_dotenv
load_dotenv(override=True)  # Load environment variables from .env file
from pprint import pprint

from langchain.agents import create_agent

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage
from langchain.messages import AIMessage
from pydantic import BaseModel

class CapitalInfo(BaseModel):
    name: str
    location: str
    vide: str
    economoy: str

system_prompt="You are a science fiction writer, create a capital city at the users request.",
model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.2)

agent = create_agent(model=model, system_prompt=system_prompt, response_format=CapitalInfo)    

response = agent.invoke(
    {"messages": [HumanMessage(content="whats the capital of the moon?")]}      
)

pprint(response["structured_response"])
print(f"Name:     {response["structured_response"].name}")
print(f"Location: {response["structured_response"].location}")
print(f"Vibe:     {response["structured_response"].vide}")
print(f"Economy:  {response["structured_response"].economoy}")
