import uuid
import time
# In-memory HashMap to store all active sessions — session_id → session data
sessions            = {}
# Session expiry time in seconds — sessions older than 30 mins get auto-deleted
SESSION_TTL     = 1800  # 30 minutes


def create_session(pdf_name: str) -> str:
    # Creates a new session with a unique UUID for the uploaded PDF
    # and stores it in the sessions HashMap with a timestamp
    session_id                  = str(uuid.uuid4())
    sessions[session_id]  = {
        "pdf_name"          : pdf_name,
        "created_at"         : time.time(),
        "status"                : "ready"
    }
    return session_id

def get_session(session_id: str) -> dict:
    # Retrieves session data for a given session ID — returns None if not found
    return sessions.get(session_id)

def cleanup_sessions():
    # Scans all sessions and deletes any older than SESSION_TTL (30 mins)
    # Returns the number of expired sessions that were cleaned up
    now          = time.time()
    expired     = [
    sid for sid, data in sessions.items()
    if now - data["created_at"] > SESSION_TTL
    ]
    for sid in expired:
        del sessions[sid]
    return len(expired)