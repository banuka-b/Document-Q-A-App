from fastapi import APIRouter
from session import cleanup_sessions
# Creates a mini router just for health routes
router      = APIRouter()


@router.get("/health")
def health():
    # Confirms the API is live and running
    return {"status": "ok"}

@router.get("/cleanup")
def run_cleanup():
    # Scans and removes all sessions older than 30 minutes
    removed     = cleanup_sessions()
    return {"removed_sessions": removed}