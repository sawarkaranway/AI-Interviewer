from google import genai
from dotenv import load_dotenv
import os
from prompt import SYSTEM_PROMPT

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

chat_history = SYSTEM_PROMPT

def think(user_input=None):
    global chat_history

    chat_history += f"\nCandidate: {user_input}\nInterviewer:"
    
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=chat_history
    )

    reply = response.text.strip()
    chat_history += reply
    return reply



