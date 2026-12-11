
import os

from dotenv import load_dotenv

from ravensbjorn.providers.groq import GroqProvider
from ravensbjorn.providers.openrouter import OpenRouterProvider


load_dotenv()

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


def create_providers():
    providers = {}

    groq_key = os.getenv("GROQ_API_KEY")
    groq_model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

    if groq_key:
        providers["groq"] = GroqProvider(groq_key, groq_model)

    router_key = os.getenv("OPENROUTER_API_KEY")
    router_model = os.getenv("OPENROUTER_MODEL")

    if router_key and router_model:
        providers["openrouter"] = OpenRouterProvider(
            router_key, router_model
        )

    return providers


def main():
    providers = create_providers()

    active_provider = os.getenv("ACTIVE_PROVIDER", "groq").lower()

    if active_provider not in providers:
        if not providers:
            print("ERROR: No valid AI providers configured.")
            return

        active_provider = next(iter(providers))

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("\n========================================")
    print("       RAVENSBJORN // INTELLIGENT SPEED")
    print("========================================")
    print(f"Provider : {active_provider}")
    print(f"Model    : {providers[active_provider].model}")
    print("----------------------------------------")
    print("Commands:")
    print("  /provider              - Show active provider")
    print("  /provider groq         - Switch to Groq")
    print("  /provider openrouter   - Switch to OpenRouter")
    print("  /model                 - Show active model")
    print("  /model <model-id>      - Change active model")
    print("  /clear                 - Reset conversation")
    print("  /exit                  - Close Ravensbjorn")
    print("========================================\n")

    while True:
        try:
            prompt = input("You > ").strip()

            if not prompt:
                continue

            command = prompt.lower()

            if command == "/exit":
                print("\nRavensbjorn signing off.")
                break

            if command == "/clear":
                messages = [
                    {"role": "system", "content": SYSTEM_PROMPT}
                ]
                print("\nConversation cleared.\n")
                continue

            if command == "/provider":
                print(f"\nActive provider: {active_provider}\n")
                continue

            if command.startswith("/provider "):
                requested = command.split(maxsplit=1)[1]

                if requested not in providers:
                    print("\nProvider unavailable or incorrectly configured.")
                    print("Available:", ", ".join(providers.keys()), "\n")
                    continue

                active_provider = requested

                print(f"\nSwitched to {active_provider}.")
                print(f"Model: {providers[active_provider].model}\n")
                continue

            if command == "/model":
                print(
                    f"\nActive model ({active_provider}): "
                    f"{providers[active_provider].model}\n"
                )
                continue

            if command.startswith("/model "):
                requested_model = prompt.split(maxsplit=1)[1].strip()

                if not requested_model:
                    print("\nPlease provide a model ID.\n")
                    continue

                providers[active_provider].model = requested_model

                print(
                    f"\nModel changed to {requested_model} "
                    f"on {active_provider}.\n"
                )
                continue

            messages.append({
                "role": "user",
                "content": prompt
            })

            print("\nRavensbjorn > ", end="", flush=True)

            answer = providers[active_provider].generate(messages)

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

