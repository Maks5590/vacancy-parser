from typing import Optional


class Vacancy:
    """Model of a single job vacancy."""

    def __init__(
        self,
        name: str,
        salary_from: Optional[int] = None,
        salary_to: Optional[int] = None,
        url: str = '',
        company_name: str = '',
        area_name: str = '',
        published_at: str = '',
    ) -> None:
        """Create a Vacancy instance."""
        self.name = name
        self.salary_from = salary_from
        self.salary_to = salary_to
        self.url = url
        self.company_name = company_name
        self.area_name = area_name
        self.published_at = published_at

    @property
    def salary(self) -> Optional[int]:
        """Average salary value for sorting and comparison."""
        if self.salary_from is not None and self.salary_to is not None:
            return (self.salary_from + self.salary_to) // 2
        if self.salary_from is not None:
            return self.salary_from
        if self.salary_to is not None:
            return self.salary_to
        return None

    def to_dict(self) -> dict:
        """Convert the instance to a dictionary for JSON saving."""
        return {
            'name': self.name,
            'salary_from': self.salary_from,
            'salary_to': self.salary_to,
            'url': self.url,
            'company_name': self.company_name,
            'area_name': self.area_name,
            'published_at': self.published_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Vacancy':
        """Create an instance from a dictionary loaded from JSON."""
        return cls(
            name=data['name'],
            salary_from=data.get('salary_from'),
            salary_to=data.get('salary_to'),
            url=data.get('url', ''),
            company_name=data.get('company_name', ''),
            area_name=data.get('area_name', ''),
            published_at=data.get('published_at', ''),
        )

    def __str__(self) -> str:
        """User-friendly string representation."""
        salary = self.salary
        salary_text = f'{salary} руб.' if salary is not None else 'зарплата не указана'
        return f'{self.name} | {self.company_name} | {self.area_name} | {salary_text}'

    def __repr__(self) -> str:
        """Developer-friendly string representation."""
        return (
            f'Vacancy(name={self.name!r}, salary_from={self.salary_from!r}, '
            f'salary_to={self.salary_to!r}, url={self.url!r})'
        )

    def __eq__(self, other: object) -> bool:
        """Two vacancies are equal if they have the same url."""
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.url == other.url

    def __lt__(self, other: 'Vacancy') -> bool:
        """Compare by salary for sorting (None goes last)."""
        if self.salary is None:
            return False
        if other.salary is None:
            return True
        return self.salary < other.salary
