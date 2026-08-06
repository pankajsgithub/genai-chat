from fastapi import FastAPI, HTTPException
from models import ChatRequest, ChatResponse, ResetResponse

from services.gemini_service import ask_gemini, reset_chat

app = FastAPI(
    title="GEN AI Chat Learning Project",
    version="1.0.0"
)


@app.get("/")
def health_check():
    return {
        "status": "Running"
    }


# @app.get("/ask")
# def ask(question: str):
#     answer = ask_gemini(question)
#     return {
#         "answer": answer
#     }


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        answer = ask_gemini(session_id=request.session_id, question=request.question)

        return ChatResponse(
            session_id=request.session_id,
            answer=answer
        )
    except Exception as error:
        print(f"Gemini Error :  {error}")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while communicating with Gemini"
        )

@app.delete("/chat/{session_id}", response_model=ResetResponse)
def delete_chat(session_id:str):
    was_deleted = reset_chat(session_id)

    if not was_deleted:
        raise HTTPException(
            status_code=404,
            detail="chat session was not found"
        )
    return ResetResponse(
        message=f"chat session '{session_id}' was reset"
    )