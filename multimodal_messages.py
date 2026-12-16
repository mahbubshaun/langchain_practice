from dotenv import load_dotenv
load_dotenv(override=True)  # Load environment variables from .env file
from pprint import pprint

from langchain.agents import create_agent

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage, AIMessage  
from ipywidgets import FileUpload
from IPython.display import display
import base64
import mimetypes
import tkinter as tk
from tkinter import filedialog

# file_path = input("Enter or drag-and-drop the path to your PNG image: ").strip().strip("'\"")

# with open(file_path, "rb") as f:
#     image_bytes = f.read()

# image_base64 = base64.b64encode(image_bytes).decode("utf-8")



model = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=1.0)
agent = create_agent(model=model,     system_prompt="You are a science fiction writer, create a capital city at the users request.",
)

# message = HumanMessage(
#     content=[
#         {"type": "text", "text": "Describe this image."},
#         {
#             "type": "image_url",
#             "image_url": {"url": f"data:image/png;base64,{image_base64}"},
#         },
#     ]
# )
# response = agent.invoke(
#     {"messages": [message]}
# )

# print(response['messages'][-1].content)

# 1. Prompt user to select an audio file
root = tk.Tk()
root.withdraw()
root.attributes('-topmost', True)

file_path = filedialog.askopenfilename(
    title="Select an audio file",
    filetypes=[
        ("Audio Files", "*.mp3 *.wav *.ogg *.flac *.m4a *.aac"),
        ("All Files", "*.*")
    ]
)

if not file_path:
    raise ValueError("No audio file selected.")

# 2. Read bytes and detect MIME type (e.g., 'audio/mpeg' or 'audio/wav')
with open(file_path, "rb") as f:
    audio_bytes = f.read()

mime_type, _ = mimetypes.guess_type(file_path)
mime_type = mime_type or "audio/mp3"  # Fallback if extension isn't recognized

audio_base64 = base64.b64encode(audio_bytes).decode("utf-8")

message = HumanMessage(
    content=[
        {"type": "text", "text": "Transcribe and summarize this audio."},
        {
            "type": "media",
            "data": audio_base64,
            "mime_type": mime_type,
        },
    ]
)

response = agent.invoke(
    {"messages": [message]}
)
print(response['messages'][-1].content)