# import time
# from typing import Dict

# SESSION_STORE: Dict[str, Dict] = {}

# def create_session(session_id: str):
#     SESSION_STORE[session_id] = {
#         "chat_history": [],
#         "created_at": time.time()
#     }

# def get_session(session_id: str):
#     return SESSION_STORE.get(session_id)

# session_store.py
import time
import threading
from typing import Dict, Optional, List, TypedDict

class SessionData(TypedDict, total=False):
    chat_history: List[dict]
    created_at: float

# In-memory (single-process) store
SESSION_STORE: Dict[str, SessionData] = {}
_STORE_LOCK = threading.RLock()

def create_session(session_id: str) -> SessionData:
    with _STORE_LOCK:
        # Idempotent create
        if session_id not in SESSION_STORE:
            SESSION_STORE[session_id] = {
                "chat_history": [],
                "created_at": time.time(),
            }
        return SESSION_STORE[session_id]

def get_session(session_id: str) -> Optional[SessionData]:
    with _STORE_LOCK:
        return SESSION_STORE.get(session_id)

def append_history(session_id: str, user_text: str, assistant_text: str = "") -> None:
    """Optional helper to record a pair (user, assistant)"""
    with _STORE_LOCK:
        s = SESSION_STORE.get(session_id)
        if not s:
            s = create_session(session_id)
        s["chat_history"].append({"user": user_text, "assistant": assistant_text})