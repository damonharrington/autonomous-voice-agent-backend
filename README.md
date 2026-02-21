# Autonomous Voice Agent Backend

## Overview
This project implements a production-grade backend system for an autonomous AI voice agent. The system is designed to manage phone-like conversation sessions, enable AI-driven decision making via structured tools, and provide full observability into LLM behavior to support rapid iteration and reliability.

The backend simulates real-world voice calls using text-based interactions, focusing on the core infrastructure required for AI phone assistants rather than telephony or speech processing.

---

## Problem Statement
AI-powered phone assistants often fail due to lack of state management, unsafe tool execution, and insufficient observability. This project addresses these challenges by building a backend-first system that allows an AI agent to autonomously handle conversations, make structured decisions, and log all interactions for debugging and iteration.

---

## Key Features
- Stateful conversation session management
- Autonomous AI agent with tool-based decision making
- Safe and structured tool execution
- LLM observability including prompt versioning, latency, and token usage
- Async backend built with FastAPI

---

## System Architecture
The system follows a modular backend architecture:

Client → API Layer → Session Manager → Agent Orchestrator → Tools / LLM  
All interactions are logged via an LLMOps layer for monitoring and analysis.

---

## Technology Stack
- **Language:** Python  
- **API Framework:** FastAPI (async)  
- **Data Validation:** Pydantic  
- **Storage:** SQLite (MVP)  
- **Agent Logic:** Custom LLM agent loop  
- **LLM Provider:** OpenAI-compatible API  
- **Testing:** pytest  

---

## Scope and Limitations
### Included
- Text-based simulation of voice calls
- Single-agent decision loop
- Backend APIs for session and message handling
- Logging and observability for LLM interactions

### Excluded
- Real telephony (e.g., Twilio, SIP)
- Speech-to-text and text-to-speech
- Frontend or UI components

---

## Future Improvements
- Multi-agent orchestration
- Real telephony integration
- Advanced memory and personalization
- Cost-aware routing and fallback models
- Dashboard for observability metrics

---

## Project Status
🚧 In active development. Backend foundations and agent orchestration are being implemented incrementally.