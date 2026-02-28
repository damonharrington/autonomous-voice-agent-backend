from typing import Dict


class AgentRouter:
    """
    Deterministic agent decision engine.
    No LLM usage in Step 1.
    """

    def decide(self, user_message: str) -> Dict[str, str]:
        message = user_message.lower().strip()

        # -------- Intent: Greeting --------
        if any(word in message for word in ["hello", "hi", "hey"]):
            return {
                "intent": "greeting",
                "response": "Hello! How can I assist you today?",
                "action": "respond"
            }

        # -------- Intent: Goodbye / End Call --------
        if any(word in message for word in ["bye", "goodbye", "thanks", "thank you"]):
            return {
                "intent": "goodbye",
                "response": "Thank you for calling. Have a great day!",
                "action": "end_call"
            }

        # -------- Intent: Help / Capability --------
        if "help" in message or "what can you do" in message:
            return {
                "intent": "capabilities",
                "response": (
                    "I can help answer questions, take notes, or route your call. "
                    "How would you like to proceed?"
                ),
                "action": "respond"
            }

        # -------- Fallback --------
        return {
            "intent": "unknown",
            "response": "I'm sorry, I didn't fully understand that. Could you rephrase?",
            "action": "respond"
        }


# Singleton instance used across the app
agent_router = AgentRouter()
