from dotenv import load_dotenv
load_dotenv(override=True)  # Load environment variables from .env file
from pprint import pprint

from langchain.agents import create_agent

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage
from langchain.messages import AIMessage

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.2)

agent = create_agent(model=model)

# response = agent.invoke(
#     {"messages": [HumanMessage(content="What's the capital of the Moon?"),
#     AIMessage(content="The capital of the Moon is Luna City."),
#     HumanMessage(content="Interesting, tell me more about Luna City")]}
# )

# pprint(response)

#STREAMING OUTPUT
for token, metadata in agent.stream(
    {"messages": [HumanMessage(content="Tell me all about Luna City, the capital of the Moon")]},
    stream_mode="messages"
):
    
     # token is a message chunk with token content
    # metadata contains which node produced the token
    if token.content:
        print(token.content[0]['text'], end="", flush=True )
