from typing import Dict
from app.llm.mock import MockLLM


class AgentRouter:
    """
    Agent decision engine using LLM abstraction.
    """

    def __init__(self):
        self.llm = MockLLM()

    def decide(self, session_id: str, user_message: str, session_store) -> Dict[str, str]:
        message = user_message.lower().strip()

        # -------- Intent: Goodbye --------
        if any(word in message for word in ["bye", "goodbye", "thanks", "thank you"]):
            return {
                "intent": "goodbye",
                "response": "Thank you for calling. Have a great day!",
                "action": "end_call"
            }

        # -------- All other cases use LLM --------
        llm_response = self.llm.call(
            session_id=session_id,
            prompt=user_message,
            session_store=session_store
        )

        return {
            "intent": "llm_response",
            "response": llm_response,
            "action": "respond"
        }


# Singleton
agent_router = AgentRouter()
