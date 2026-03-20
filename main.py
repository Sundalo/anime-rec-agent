"""
Anime Recommendation Agent — CLI Interface

Run this to chat with the agent in your terminal.
"""

from agent import AnimeAgent
import config


def main():
    print("=" * 60)
    print("  🎬  Anime Recommendation Agent")
    print(f"  Provider: {config.LLM_PROVIDER.upper()}")
    print("=" * 60)
    print("  Tell me what kind of anime you're in the mood for!")
    print("  Type 'quit' to exit, 'reset' to start over.")
    print("=" * 60)
    print()

    agent = AnimeAgent()

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nSee you next time! 👋")
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("\nSee you next time! 👋")
            break

        if user_input.lower() == "reset":
            agent.reset()
            print("\n🔄 Conversation reset. What are you in the mood for?\n")
            continue

        try:
            response = agent.chat(user_input)
            print(f"\nAgent: {response}\n")
        except Exception as e:
            print(f"\n❌ Error: {e}\n")
            print("Check that your API key is set in .env and try again.\n")


if __name__ == "__main__":
    main()
