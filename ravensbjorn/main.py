
import os

from dotenv import load_dotenv
from groq import Groq


load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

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


def main():
    if not API_KEY:
        print("ERROR: Groq API key is missing.")
        print("Check your .env file.")
        return

    client = Groq(api_key=API_KEY)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    print("\n========================================")
    print("       RAVENSBJORN // INTELLIGENT SPEED")
    print("========================================")
    print(f"Provider : Groq")
    print(f"Model    : {MODEL}")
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

            completion = client.chat.completions.create(
                model=MODEL,
                messages=messages,
            )

            answer = completion.choices[0].message.content or ""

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

