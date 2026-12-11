
import os

from dotenv import load_dotenv

from ravensbjorn.providers.groq import GroqProvider
from ravensbjorn.providers.openrouter import OpenRouterProvider


load_dotenv()

ACTIVE_PROVIDER = os.getenv("ACTIVE_PROVIDER", "groq").lower()

SYSTEM_PROMPT = """
You are Ravensbjorn, a cloud-powered AI assistant.

Your guiding principle is INTELLIGENT SPEED.

Your areas of assistance include:
- Software engineering
- Computer science
- Systems architecture
- Computational performance engineering
- Technical research
- General reasoning and learning

Explain complex ideas clearly.
Prioritize first principles and logical reasoning.
Be technically accurate.
Acknowledge uncertainty rather than inventing answers.
"""


def create_provider():
    if ACTIVE_PROVIDER == "groq":
        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing from .env")

        return GroqProvider(api_key=api_key, model=model)

    elif ACTIVE_PROVIDER == "openrouter":
        api_key = os.getenv("OPENROUTER_API_KEY")
        model = os.getenv("OPENROUTER_MODEL")

        if not api_key:
            raise ValueError("OPENROUTER_API_KEY is missing from .env")

        if not model:
            raise ValueError("OPENROUTER_MODEL is missing from .env")

        return OpenRouterProvider(api_key=api_key, model=model)

    else:
        raise ValueError(
            f"Unknown provider: {ACTIVE_PROVIDER}. "
            "Choose groq or openrouter."
        )


def main():
    try:
        provider = create_provider()
    except ValueError as error:
        print(f"\nCONFIGURATION ERROR: {error}")
        return

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("\n========================================")
    print("       RAVENSBJORN // INTELLIGENT SPEED")
    print("========================================")
    print(f"Provider : {ACTIVE_PROVIDER}")
    print("----------------------------------------")
    print("Commands:")
    print("  /clear  - Reset conversation")
    print("  /exit   - Close Ravensbjorn")
    print("========================================\n")

    while True:
        try:
            prompt = input("You > ").strip()

            if not prompt:
                continue

            if prompt.lower() == "/exit":
                print("\nRavensbjorn signing off.")
                break

            if prompt.lower() == "/clear":
                messages = [
                    {"role": "system", "content": SYSTEM_PROMPT}
                ]
                print("\nConversation cleared.\n")
                continue

            messages.append({
                "role": "user",
                "content": prompt
            })

            print("\nRavensbjorn > ", end="", flush=True)

            answer = provider.generate(messages)

            print(answer)
            print()

            messages.append({
                "role": "assistant",
                "content": answer
            })

        except KeyboardInterrupt:
            print("\n\nRavensbjorn signing off.")
            break

        except Exception as error:
            print(f"\n\nAPI ERROR: {error}\n")

            if messages and messages[-1]["role"] == "user":
                messages.pop()


if __name__ == "__main__":
    main()

