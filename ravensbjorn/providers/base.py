
from abc import ABC, abstractmethod


class AIProvider(ABC):
    """
    Common interface for all Ravensbjorn AI providers.
    """

    @abstractmethod
    def generate(self, messages: list[dict[str, str]]) -> str:
        """
        Send conversation messages to an AI provider
        and return its text response.
        """
        raise NotImplementedError

