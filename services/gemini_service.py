import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env file.")

if not model_name:
    raise RuntimeError("GEMINI_MODEL is missing from the .env file")

client = genai.Client(api_key=api_key)

SYSTEM_PROMPT = """
    You are a helpful AI tutor.
    
    Explain concept clearly.
    use examples whenever possible.
    Keep answers concise.
    """

# Temporary in-memory storage.

chat_sessions = {}


def get_or_create_chat(session_id: str):
    if session_id not in chat_sessions:
        chat_sessions[session_id] = client.chats.create(
            model=model_name,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT
            )
        )
    return chat_sessions[session_id]


def ask_gemini(session_id: str, question: str) -> str:

    chat = get_or_create_chat(session_id)
    response = chat.send_message(question)

    if not response.text:
        raise RuntimeError("Gemini returned an empty response")

    return response.text

    # prompt = f"""
    # {SYSTEM_PROMPT}

    # Question:
    # {question}
    # """
    # try:
    #     response = client.models.generate_content(
    #         model=model_name,
    #         contents=prompt
    #     )
    #     return response.text

    # except Exception as e:

    #     print(e)
    #     return "Something went wrong while talking to Gemini Tool"


def reset_chat(session_id: str) -> bool:
    if session_id in chat_sessions:
        del chat_sessions[session_id]
        return True
    return False
