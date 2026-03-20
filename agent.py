"""
Anime Recommendation Agent

Manages conversation history and orchestrates calls to the LLM provider.
"""

import config
import llm_provider


class AnimeAgent:
    def __init__(self):
        self.conversation_history: list[dict] = []
        self.system_prompt = config.SYSTEM_PROMPT

    def chat(self, user_message: str) -> str:
        """Send a message and get a response, maintaining conversation history."""
        self.conversation_history.append({
            "role": "user",
            "content": user_message,
        })

        response = llm_provider.get_completion(
            messages=self.conversation_history,
            system=self.system_prompt,
        )

        self.conversation_history.append({
            "role": "assistant",
            "content": response,
        })

        return response

    def reset(self):
        """Clear conversation history to start fresh."""
        self.conversation_history = []

    def get_history(self) -> list[dict]:
        """Return the current conversation history."""
        return self.conversation_history.copy()
