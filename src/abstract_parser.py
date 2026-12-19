from abc import ABC, abstractmethod
from typing import List

from src.vacancy import Vacancy


class BaseParser(ABC):
    """Abstract base class for vacancy parsers."""

    @abstractmethod
    def load_vacancies(self, search_text: str, count: int = 50) -> List[Vacancy]:
        """Load vacancies from the API by search text."""
        pass

    @abstractmethod
    def get_url(self) -> str:
        """Return the API URL for this parser."""
        pass
