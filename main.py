from fastapi import FastAPI

from services.gemini_service import ask_gemini

app = FastAPI()

@app.get("/")
def health():
    return {
        "status":"Running"
    }

@app.get("/ask")
def ask(question: str):
    answer = ask_gemini(question)
    return {
        "answer": answer
    }