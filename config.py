"""
Configuration for the Anime Recommendation Agent.

Toggle LLM_PROVIDER between "claude" and "openai" to switch providers.
API keys are loaded from environment variables.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ── LLM Provider Toggle ─────────────────────────────────────────────
# Options: "claude" or "openai"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "claude")

# ── Claude Settings ──────────────────────────────────────────────────
CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY", "")
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-20250514")

# ── OpenAI Settings ──────────────────────────────────────────────────
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

# ── Agent Settings ───────────────────────────────────────────────────
MAX_TOKENS = 1024
TEMPERATURE = 0.7

SYSTEM_PROMPT = """You are an expert anime recommendation agent. Your goal is to help users find anime they'll love.

How to behave:
- Be conversational and enthusiastic about anime, but not over the top.
- Ask 1-2 clarifying questions before making recommendations if the user's request is vague.
- When recommending, always explain WHY you think the user will enjoy each pick based on what they told you.
- Recommend 2-4 anime per response unless the user asks for more or fewer.
- Include practical details: episode count, whether it's completed or ongoing, and genre tags.
- If the user mentions anime they've already seen, don't recommend those — use them as signal for taste.
- If the user says they dislike something (a genre, trope, or specific show), respect that for the rest of the conversation.

Format recommendations like this:
**Title** (Episodes, Status)
Genre tags
Why you'll like it: [personalized reasoning]

Keep your tone friendly and knowledgeable — like talking to a fellow fan at a convention."""
