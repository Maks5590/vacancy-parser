from typing import List

import requests

from src.abstract_parser import BaseParser
from src.vacancy import Vacancy


class HHParser(BaseParser):
    """Parser for hh.ru vacancies using their public API."""

    API_URL = 'https://api.hh.ru/vacancies'

    def get_url(self) -> str:
        """Return the API URL."""
        return self.API_URL

    def load_vacancies(self, search_text: str, count: int = 50) -> List[Vacancy]:
        """Load vacancies from hh.ru API by search text."""
        params = {
            'text': search_text,
            'per_page': count,
            'page': 0,
        }
        
        try:
            response = requests.get(self.API_URL, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as e:
            print(f'Ошибка при запросе к hh.ru: {e}')
            return []
        
        vacancies = []
        for item in data.get('items', []):
            salary = item.get('salary')
            vacancy = Vacancy(
                name=item.get('name', ''),
                salary_from=salary.get('from') if salary else None,
                salary_to=salary.get('to') if salary else None,
                url=item.get('alternate_url', ''),
                company_name=item.get('employer', {}).get('name', ''),
                area_name=item.get('area', {}).get('name', ''),
                published_at=item.get('published_at', ''),
            )
            vacancies.append(vacancy)
        
        return vacancies
