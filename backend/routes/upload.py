from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import uuid
import os
from rag import index_pdf, delete_session
from session import create_session
# Creates a mini router just for upload routes
router      = APIRouter()


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    # Accepts a PDF upload, indexes it into ChromaDB, returns session_id
    # Reject non-PDF files
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files allowed")
    # Save file temporarily with unique name to avoid conflicts
    temp_path       = f"temp_{uuid.uuid4()}.pdf"
    try:
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        # Create session and index PDF into ChromaDB
        session_id      = create_session(file.filename)
        chunk_count     = index_pdf(session_id, temp_path)
    finally:
        # Always remove temp file whether success or error
        if os.path.exists(temp_path):
            os.remove(temp_path)
    return {
        "session_id" : session_id,
        "filename"   : file.filename,
        "chunks"     : chunk_count,
        "message"    : "PDF indexed successfully"
    }

@router.delete("/session/{session_id}")
def remove_session(session_id: str):
    # Deletes a user's ChromaDB collection and frees memory
    delete_session(session_id)
    return {"message": f"Session {session_id} deleted"}