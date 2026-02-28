import time
from typing import Dict


class MockLLM:
    def __init__(self, provider_name: str = "mock-llm"):
        self.provider_name = provider_name

    def call(self, session_id: str, prompt: str, session_store) -> str:
        start_time = time.time()

        # Simulated LLM processing
        history = session_store.get_session(session_id)["history"]
        response = (
            f"I understand your question: '{prompt}'. "
            f"This is a mock response. "
            f"(history size: {len(history)})"
        )

        latency_ms = int((time.time() - start_time) * 1000)

        # Log the LLM call
        session_store.log_llm_call(
            session_id=session_id,
            provider=self.provider_name,
            prompt=prompt,
            response=response,
            latency_ms=latency_ms
        )

        return response
