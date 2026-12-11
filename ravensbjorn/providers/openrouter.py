
import httpx

from ravensbjorn.providers.base import AIProvider


class OpenRouterProvider(AIProvider):
    """
    OpenRouter implementation of the Ravensbjorn provider contract.
    """

    API_URL = "https://openrouter.ai/api/v1/chat/completions"

    def __init__(self, api_key: str, model: str):
        self.api_key = api_key
        self.model = model

    def generate(self, messages: list[dict[str, str]]) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": messages,
        }

        response = httpx.post(
            self.API_URL,
            headers=headers,
            json=payload,
            timeout=60.0,
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"] or ""

