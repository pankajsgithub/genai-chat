import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

print("Test")
def ask_gemini(question: str) -> str:

    prompt = f"""
    You are a helpful AI tutor.
    Explain in simple language.
    Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )
    return response.text
