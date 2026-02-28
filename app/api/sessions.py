from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from uuid import uuid4

from app.sessions.store import session_store
from app.agent.router import agent_router

router = APIRouter()


# -----------------------
# Request Models
# -----------------------

class CreateSessionRequest(BaseModel):
    caller_id: str
    initial_message: str


class MessageRequest(BaseModel):
    message: str


# -----------------------
# Create Session
# -----------------------

@router.post("/sessions")
def create_session(payload: CreateSessionRequest):
    session_id = str(uuid4())

    session_store.create_session(
        session_id=session_id,
        caller_id=payload.caller_id,
        initial_message=payload.initial_message
    )

    return {
        "session_id": session_id,
        "status": "active"
    }


# -----------------------
# Send Message
# -----------------------

@router.post("/sessions/{session_id}/message")
def send_message(session_id: str, payload: MessageRequest):
    session = session_store.get_session(session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    if session["status"] != "active":
        raise HTTPException(status_code=400, detail="Session is not active")

    # 1️⃣ Store user message
    session_store.append_message(
        session_id=session_id,
        role="user",
        content=payload.message
    )

    # 2️⃣ Agent decision
    decision = agent_router.decide(
        session_id=session_id,
        user_message=payload.message,
        session_store=session_store
    )

    # 3️⃣ Store agent response
    session_store.append_message(
        session_id=session_id,
        role="agent",
        content=decision["response"]
    )

    # 4️⃣ End session if needed
    if decision["action"] == "end_call":
        session_store.end_session(session_id)

    return {
        "session_id": session_id,
        "agent_response": decision["response"],
        "action_taken": decision["action"]
    }
