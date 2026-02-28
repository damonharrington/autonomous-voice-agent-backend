class AgentPolicy:
    """
    Rule-based decision policy for the AI agent.
    This can later be replaced or augmented by an LLM-based planner.
    """

    def decide(self, user_message: str) -> dict:
        text = user_message.lower().strip()

        # End-call intent detection
        if any(keyword in text for keyword in ["bye", "goodbye", "hang up", "thanks"]):
            return {
                "action": "end_call",
                "response": "Thank you for calling. Have a great day!"
            }

        # Help intent
        if "help" in text:
            return {
                "action": "respond",
                "response": "I can help answer questions, take notes, or route your call."
            }

        # Default fallback
        return {
            "action": "respond",
            "response": "Could you please clarify what you need help with?"
        }
