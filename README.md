# Autonomous Voice Agent Backend

A production-style FastAPI backend simulating an autonomous AI voice agent with
session memory, agent decision routing, and LLM abstraction.

## Features
- Session lifecycle management
- Agent decision engine
- LLM abstraction (mocked)
- Conversation history tracking
- LLM call logging

## Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn

## Run Locally
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
