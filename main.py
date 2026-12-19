import json
import os
from typing import List, Optional

from src.hh_parser import HHParser
from src.vacancy import Vacancy


DATA_FILE = 'data/vacancies.json'


def save_vacancies(vacancies: List[Vacancy]) -> None:
    """Save vacancies list to JSON file."""
    os.makedirs('data', exist_ok=True)
    data = [v.to_dict() for v in vacancies]
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f'Сохранено {len(vacancies)} вакансий в {DATA_FILE}')


def load_vacancies() -> List[Vacancy]:
    """Load vacancies from JSON file."""
    if not os.path.exists(DATA_FILE):
        print(f'Файл {DATA_FILE} не найден')
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return [Vacancy.from_dict(item) for item in data]


def filter_vacancies(
    vacancies: List[Vacancy],
    min_salary: Optional[int] = None,
    city: Optional[str] = None,
    keyword: Optional[str] = None,
) -> List[Vacancy]:
    """Filter vacancies by salary, city, or keyword."""
    result = vacancies
    
    if min_salary is not None:
        result = [v for v in result if v.salary is not None and v.salary >= min_salary]
    
    if city is not None:
        result = [v for v in result if city.lower() in v.area_name.lower()]
    
    if keyword is not None:
        result = [v for v in result if keyword.lower() in v.name.lower()]
    
    return result


def main() -> None:
    """Main entry point: parse, save, filter, and display vacancies."""
    parser = HHParser()
    
    search_text = input('Введите поисковый запрос (например, Python): ')
    count = int(input('Сколько вакансий загрузить (по умолчанию 20): ') or 20)
    
    print(f'\nЗагружаю вакансии с {parser.get_url()}...')
    vacancies = parser.load_vacancies(search_text, count)
    
    if not vacancies:
        print('Вакансии не найдены')
        return
    
    save_vacancies(vacancies)
    
    print('\n--- Фильтрация ---')
    min_salary = input('Минимальная зарплата (Enter — пропустить): ')
    min_salary = int(min_salary) if min_salary else None
    
    city = input('Город (Enter — пропустить): ') or None
    keyword = input('Ключевое слово в названии (Enter — пропустить): ') or None
    
    filtered = filter_vacancies(vacancies, min_salary, city, keyword)
    
    if not filtered:
        print('По заданным критериям ничего не найдено')
        return
    
    print(f'\nНайдено {len(filtered)} вакансий:\n')
    for i, v in enumerate(filtered[:10], 1):
        print(f'{i}. {v}')
    
    if len(filtered) > 10:
        print(f'... и ещё {len(filtered) - 10}')


if __name__ == '__main__':
    main()
