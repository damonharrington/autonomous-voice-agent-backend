from app.agent.policy import AgentPolicy
from app.llm.mock import MockLLM


class AgentRouter:
    """
    Orchestrates agent decision-making and execution.
    - Policy decides WHAT to do
    - Router decides HOW to do it
    """

    def __init__(self):
        self.policy = AgentPolicy()
        self.llm = MockLLM()

    def decide(self, session_id: str, user_message: str, session_store) -> dict:
        # Step 1: Decide intent/action
        decision = self.policy.decide(user_message)

        action = decision["action"]

        # Step 2: Execute based on action
        if action == "end_call":
            return {
                "response": decision["response"],
                "action": "end_call"
            }

        # Step 3: LLM-backed response
        llm_response = self.llm.call(
            session_id=session_id,
            prompt=user_message,
            session_store=session_store
        )

        return {
            "response": llm_response,
            "action": "respond"
        }


# Singleton router used by FastAPI
agent_router = AgentRouter()
