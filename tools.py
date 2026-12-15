from dotenv import load_dotenv

load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from pprint import pprint


@tool
def square_root(x: float) -> float:
    """Returns the square root of a number."""
    print(f"Calculating the square root of {x}...")
    return x ** 0.5

# square_root.invoke({ "x": 467})
model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=1.0)
agent = create_agent(model=model, tools= [square_root],
                     system_prompt="You are a helpful assistant that can calculate the square root of a number. Use the provided tool to perform the calculation when necessary.")
question = HumanMessage(content="What is the square root of 555?")
response = agent.invoke({"messages": [question]})
print(response['messages'][-1].content)
print(response["messages"][1].tool_calls)