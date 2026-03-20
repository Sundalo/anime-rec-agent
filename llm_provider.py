"""
LLM Provider Abstraction Layer

Provides a unified interface for interacting with Claude or OpenAI.
Switch providers by changing LLM_PROVIDER in config.py or your .env file.
"""

import config


def _get_provider():
    """Return the appropriate provider module based on config."""
    provider = config.LLM_PROVIDER.lower()
    if provider == "claude":
        return ClaudeProvider()
    elif provider == "openai":
        return OpenAIProvider()
    else:
        raise ValueError(f"Unknown LLM provider: {provider}. Use 'claude' or 'openai'.")


class ClaudeProvider:
    def __init__(self):
        import anthropic
        self.client = anthropic.Anthropic(api_key=config.CLAUDE_API_KEY)
        self.model = config.CLAUDE_MODEL

    def get_completion(self, messages: list[dict], system: str = "") -> str:
        """Get a chat completion from Claude."""
        response = self.client.messages.create(
            model=self.model,
            max_tokens=config.MAX_TOKENS,
            temperature=config.TEMPERATURE,
            system=system,
            messages=messages,
        )
        return response.content[0].text

    def get_embedding(self, text: str) -> list[float]:
        """
        Claude doesn't have a native embedding endpoint yet.
        For Phase 2 RAG, we'll use a local embedding model (e.g. sentence-transformers)
        or fall back to OpenAI embeddings regardless of chat provider.
        """
        raise NotImplementedError(
            "Claude does not offer an embeddings API. "
            "Use a local model or OpenAI embeddings for the RAG layer."
        )


class OpenAIProvider:
    def __init__(self):
        from openai import OpenAI
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.model = config.OPENAI_MODEL

    def get_completion(self, messages: list[dict], system: str = "") -> str:
        """Get a chat completion from OpenAI."""
        full_messages = []
        if system:
            full_messages.append({"role": "system", "content": system})
        full_messages.extend(messages)

        response = self.client.chat.completions.create(
            model=self.model,
            max_tokens=config.MAX_TOKENS,
            temperature=config.TEMPERATURE,
            messages=full_messages,
        )
        return response.choices[0].message.content

    def get_embedding(self, text: str) -> list[float]:
        """Get an embedding vector from OpenAI."""
        response = self.client.embeddings.create(
            model="text-embedding-3-small",
            input=text,
        )
        return response.data[0].embedding


# ── Public API ───────────────────────────────────────────────────────

_provider = None


def _ensure_provider():
    global _provider
    if _provider is None:
        _provider = _get_provider()
    return _provider


def get_completion(messages: list[dict], system: str = "") -> str:
    """Get a chat completion from the configured LLM provider."""
    return _ensure_provider().get_completion(messages, system)


def get_embedding(text: str) -> list[float]:
    """Get an embedding vector. Uses OpenAI or local model regardless of chat provider."""
    return _ensure_provider().get_embedding(text)
