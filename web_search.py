from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from typing import Dict, Any
from tavily import TavilyClient
from pprint import pprint

tavily_client = TavilyClient()

@tool
def web_search(query: str) -> Dict[str, Any]:
    """Search the web for a given query and return the results."""
    return tavily_client.search(query=query)

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=1.0)
agent = create_agent(model=model, tools=[web_search],
                     system_prompt="You are a helpful assistant that can search the web for information. Use the provided tool to perform the search when necessary.")
question = HumanMessage(content="who is the mayor elected in 2026 of new york city?")
response = agent.invoke({"messages": [question]})
print(response['messages'][-1].content)
print(response["messages"][1].tool_calls)