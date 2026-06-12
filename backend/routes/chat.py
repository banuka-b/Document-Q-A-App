from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from rag import search
from session import get_session
from groq_client import stream_answer
# Creates a mini router just for chat routes
router = APIRouter()

class AskRequest(BaseModel):
    # Defines expected shape of the /ask request body
    session_id : str
    question   : str

@router.post("/ask")
async def ask_question(req: AskRequest):
    # Accepts a question + session_id, streams back an AI answer
    # Check session exists before proceeding
    session = get_session(req.session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    # Retrieve top 3 relevant chunks from ChromaDB
    chunks = search(req.session_id, req.question)
    # Stream Groq response back to client
    return StreamingResponse(
        stream_answer(req.question, chunks),
        media_type="text/plain")