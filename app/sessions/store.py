from typing import Dict
from datetime import datetime


class SessionStore:
    def __init__(self):
        self.sessions: Dict[str, dict] = {}

    def create_session(self, session_id: str, caller_id: str, initial_message: str):
        self.sessions[session_id] = {
            "session_id": session_id,
            "caller_id": caller_id,
            "status": "active",
            "created_at": datetime.utcnow(),
            "history": [
                {"role": "user", "content": initial_message}
            ],
            # Store LLM call logs per session
            "llm_calls": []
        }

    def get_session(self, session_id: str) -> dict | None:
        return self.sessions.get(session_id)

    def append_message(self, session_id: str, role: str, content: str):
        session = self.get_session(session_id)
        if not session:
            return

        session["history"].append({
            "role": role,
            "content": content
        })

    def log_llm_call(
        self,
        session_id: str,
        provider: str,
        prompt: str,
        response: str,
        latency_ms: int
    ):
        session = self.get_session(session_id)
        if not session:
            return

        session["llm_calls"].append({
            "timestamp": datetime.utcnow().isoformat(),
            "provider": provider,
            "prompt": prompt,
            "response": response,
            "latency_ms": latency_ms
        })

    def end_session(self, session_id: str):
        session = self.get_session(session_id)
        if session:
            session["status"] = "ended"


# Singleton instance used across the app
session_store = SessionStore()
