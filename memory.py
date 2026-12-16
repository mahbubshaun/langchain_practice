from dotenv import load_dotenv
load_dotenv(override=True)  # Load environment variables from .env file
from pprint import pprint

from langchain.agents import create_agent

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage, AIMessage
from langgraph.checkpoint.memory import InMemorySaver

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.2)

agent = create_agent(model=model, checkpointer=InMemorySaver())    
config = {"configurable": {"thread_id": "1"}}

response = agent.invoke(
    {"messages": [HumanMessage(content="Hi, my name is shaun!")]}, config      
)
pprint(response['messages'][-1].content)

response = agent.invoke(
    {"messages": [HumanMessage(content="Whats my name?")]}, config      
)
pprint(response['messages'][-1].content)

