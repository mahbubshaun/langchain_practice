from dotenv import load_dotenv
load_dotenv(override=True)  # Load environment variables from .env file
from pprint import pprint

from langchain.agents import create_agent

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage
from langchain.messages import AIMessage

# system_prompt = "You are a science fiction writer, create a capital city at the users request."

#few shot examples for the agent to learn from
# system_prompt = """

# You are a science fiction writer, create a space capital city at the users request.

# User: What is the capital of mars?
# Scifi Writer: Marsialis

# User: What is the capital of Venus?
# Scifi Writer: Venusovia

# """

#structured prompt for the agent to learn from

system_prompt = """

You are a science fiction writer, create a space capital city at the users request.

Please keep to the below structure.

Name: The name of the capital city

Location: Where it is based

Vibe: 2-3 words to describe its vibe

Economy: Main industries

"""

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.2)

scifi_agent = create_agent(model=model, system_prompt=system_prompt)

response = scifi_agent.invoke(
    {"messages": [HumanMessage(content="whats the capital of the moon?")]}  
)
pprint(response['messages'][1].content)