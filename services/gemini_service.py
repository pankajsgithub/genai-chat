import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def ask_gemini(question: str) -> str:

    SYSTEM_PROMPT = """
    You are a helpful AI tutor.
    
    Explain concept clearly.
    use examples whenever possible.
    Keep answers concise.
    """

    prompt = f"""
    {SYSTEM_PROMPT}

    Question:
    {question}
    """
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:

        print(e)
        return "Something went wrong while talking to Gemini Tool"