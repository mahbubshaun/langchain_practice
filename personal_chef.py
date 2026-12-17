from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from typing import Dict, Any
from tavily import TavilyClient
from pprint import pprint
from langgraph.checkpoint.memory import InMemorySaver
import base64
import mimetypes

tavily_client = TavilyClient()

file_path = input("Enter or drag-and-drop the path to your PNG image: ").strip().strip("'\"")

with open(file_path, "rb") as f:
    image_bytes = f.read()

image_base64 = base64.b64encode(image_bytes).decode("utf-8")


@tool
def web_search(query: str) -> Dict[str, Any]:
    """Search the web for recipe"""
    return tavily_client.search(query=query)

system_prompt="You are a personal chef, create a recipe at the users request from the users uploaded image of fridge contents. Use the provided tool to perform the search when necessary.",
   
config = {"configurable": {"thread_id": "1"}}
model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=1.0)
agent = create_agent(model=model, tools=[web_search],
                     system_prompt=system_prompt, checkpointer=InMemorySaver())


message = HumanMessage(
    content=[
        {"type": "text", "text": "Suggest a recipe based on the contents of this image."},
        {
            "type": "image_url",
            "image_url": {"url": f"data:image/png;base64,{image_base64}"},
        },
    ]
)

response = agent.invoke(
    {"messages": [message]}, config
)

pprint(response['messages'][-1].content)

message = HumanMessage(
    content=[
        {"type": "text", "text": "Provide the nutitional information for the recipe you suggested"},
     
    ]
)

response = agent.invoke(
    {"messages": [message]}, config
)
pprint(response['messages'][-1].content)
