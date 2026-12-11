
from groq import Groq

from ravensbjorn.providers.base import AIProvider


class GroqProvider(AIProvider):
    """
    Groq implementation of the Ravensbjorn provider contract.
    """

    def __init__(self, api_key: str, model: str):
        self.client = Groq(api_key=api_key)
        self.model = model

    def generate(self, messages: list[dict[str, str]]) -> str:
        completion = self.client.chat.completions.create(
    model=self.model,
    messages=messages,
    reasoning_effort="high",
        )

        return completion.choices[0].message.content or ""

