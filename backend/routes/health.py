from fastapi import APIRouter
from session import cleanup_sessions

# Creates a mini router just for health routes
router      = APIRouter()


# Confirms the API is live and running
@router.get("/health")
def health():
    return {"status": "ok"}

# Scans and removes all sessions older than 30 minutes
@router.get("/cleanup")
def run_cleanup():
    removed = cleanup_sessions()
    return {"removed_sessions": removed}