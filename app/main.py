from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from uuid import uuid4

from app.agent.router import agent_router
from app.sessions.store import session_store

app = FastAPI(title="Autonomous Voice Agent Backend")


# -----------------------
# Health Check
# -----------------------
@app.get("/health")
async def health_check():
    return {"status": "ok"}


# -----------------------
# Request / Response Models
# -----------------------
class StartSessionRequest(BaseModel):
    caller_id: str
    initial_message: str


class StartSessionResponse(BaseModel):
    session_id: str
    status: str
    agent_response: str


class MessageRequest(BaseModel):
    message: str


class MessageResponse(BaseModel):
    agent_response: str
    action_taken: str


class SessionState(BaseModel):
    role: str
    content: str


class SessionResponse(BaseModel):
    session_id: str
    status: str
    history: List[SessionState]


# -----------------------
# API Endpoints
# -----------------------
@app.post("/sessions/start", response_model=StartSessionResponse)
async def start_session(request: StartSessionRequest):
    session_id = str(uuid4())

    # Create session
    session_store.create_session(
        session_id=session_id,
        caller_id=request.caller_id,
        initial_message=request.initial_message
    )

    # Initial agent greeting
    agent_response = "Hello, I am your AI assistant. How can I help you today?"
    session_store.append_message(session_id, "agent", agent_response)

    return StartSessionResponse(
        session_id=session_id,
        status="active",
        agent_response=agent_response
    )


@app.post("/sessions/{session_id}/message", response_model=MessageResponse)
async def send_message(session_id: str, request: MessageRequest):
    session = session_store.get_session(session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    if session["status"] != "active":
        raise HTTPException(status_code=400, detail="Session is not active")

    # Store user message
    session_store.append_message(
        session_id=session_id,
        role="user",
        content=request.message
    )

    # Agent decision routing (business logic only)
    decision = agent_router.decide(
    session_id=session_id,
    user_message=request.message,
    session_store=session_store
)

    agent_response = decision["response"]
    action_taken = decision["action"]

    # Store agent response
    session_store.append_message(
        session_id=session_id,
        role="agent",
        content=agent_response
    )

    # End session if agent decides to
    if action_taken == "end_call":
        session_store.end_session(session_id)

    return MessageResponse(
        agent_response=agent_response,
        action_taken=action_taken
    )


@app.get("/sessions/{session_id}", response_model=SessionResponse)
async def get_session(session_id: str):
    session = session_store.get_session(session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    return SessionResponse(
        session_id=session["session_id"],
        status=session["status"],
        history=session["history"]
    )


@app.get("/sessions/{session_id}/logs")
async def get_session_logs(session_id: str):
    session = session_store.get_session(session_id)

    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    # Placeholder for future LLM / tool call logs
    return {
        "session_id": session_id,
        "llm_calls": []
    }
