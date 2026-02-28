from app.llm.base import BaseLLM


class MockLLM(BaseLLM):
    """
    Deterministic mock LLM used for development and testing.
    """

    def call(self, session_id: str, prompt: str, session_store) -> str:
        # Access conversation history if needed
        session = session_store.get_session(session_id)
        history_length = len(session["history"]) if session else 0

        return (
            f"I understand your question: '{prompt}'. "
            f"This is a mock response. (history size: {history_length})"
        )
