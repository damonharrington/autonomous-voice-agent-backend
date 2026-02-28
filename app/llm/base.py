from abc import ABC, abstractmethod


class BaseLLM(ABC):
    """
    Abstract base class for all LLM implementations.
    Enforces a stable contract for LLM calls.
    """

    @abstractmethod
    def call(self, session_id: str, prompt: str, session_store) -> str:
        """
        Execute an LLM call.

        Args:
            session_id: Active session identifier
            prompt: User input
            session_store: SessionStore for context access

        Returns:
            Generated agent response
        """
        pass
