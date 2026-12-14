#initializing model

from dotenv import load_dotenv
load_dotenv(override=True)  # Load environment variables from .env file
from pprint import pprint
from langchain_google_genai import ChatGoogleGenerativeAI

model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0.2)

response = model.invoke("whats the capital of the Moon?")

pprint(response.text)


#initializing agent & invoking it
