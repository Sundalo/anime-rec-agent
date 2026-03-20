# 🎬 Anime Recommendation Agent

A conversational AI agent that helps you discover anime tailored to your taste. Describe what you're in the mood for, and the agent recommends shows with personalized reasoning.

## Architecture

```
User (CLI / Web) → Agent → LLM Provider Abstraction → Claude or OpenAI
                              │
                              ├── config.py         (provider toggle + settings)
                              ├── llm_provider.py   (unified API wrapper)
                              ├── agent.py          (conversation state + orchestration)
                              └── main.py           (CLI interface)
```

**Provider-agnostic design:** Swap between Claude and OpenAI by changing one environment variable. The abstraction layer normalizes both APIs behind `get_completion()` and `get_embedding()` interfaces.

## Quickstart

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/anime-rec-agent.git
cd anime-rec-agent

# Set up environment
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Configure your API key
cp .env.example .env
# Edit .env and add your Claude or OpenAI API key

# Run the agent
python main.py
```

## Configuration

Edit `.env` to customize:

| Variable | Default | Description |
|---|---|---|
| `LLM_PROVIDER` | `claude` | `claude` or `openai` |
| `CLAUDE_API_KEY` | — | Your Anthropic API key |
| `OPENAI_API_KEY` | — | Your OpenAI API key |
| `CLAUDE_MODEL` | `claude-sonnet-4-20250514` | Claude model to use |
| `OPENAI_MODEL` | `gpt-4o` | OpenAI model to use |

## Example Conversation

```
You: I just finished Steins;Gate and I want something with a similar vibe

Agent: Great taste! Steins;Gate has such a unique blend of sci-fi thriller
and emotional character work. Let me ask — what hit hardest for you: the
time-travel mechanics and puzzle-solving, or the emotional stakes and
character relationships?

You: Definitely the emotional stakes, but I liked that it was smart too

Agent: Perfect, here are some picks...
```

## Roadmap

- [x] Phase 1: Core agent with provider abstraction
- [ ] Phase 2: Data layer — AniList API integration + grounded recommendations
- [ ] Phase 3: Multi-turn memory + preference tracking
- [ ] Phase 4: Web front-end + deployment

## Tech Stack

- Python 3.11+
- Anthropic Claude API / OpenAI API
- python-dotenv for config management

## License

MIT
