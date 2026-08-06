from fastapi import FastAPI
from models import ChatRequest, ChatResponse

from services.gemini_service import ask_gemini

app = FastAPI()


@app.get("/")
def health():
    return {
        "status": "Running"
    }


@app.get("/ask")
def ask(question: str):
    answer = ask_gemini(question)
    return {
        "answer": answer
    }


@app.post("/chat")
def chat(request: ChatRequest):
    answer = ask_gemini(request.question)

    return ChatResponse(
        answer=answer
    )
