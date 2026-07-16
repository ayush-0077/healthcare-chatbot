import os
import google.generativeai as genai
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def get_response(messages):

    conversation = ""

    for msg in messages:
        conversation += f"{msg.sender}: {msg.text}\n"

    prompt = f"""
{SYSTEM_PROMPT}

Conversation:

{conversation}

AI:
"""

    response = model.generate_content(prompt)

    return response.text