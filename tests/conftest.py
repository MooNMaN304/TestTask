import pytest
from src.models.models_employee import Employee


@pytest.fixture
def sample_employees():
    """Пример списка сотрудников для тестов."""
    return [
        Employee(
            name="Alex Ivanov",
            position="Backend Developer",
            completed_tasks=45,
            performance=4.8,
            skills="Python, Django, PostgreSQL, Docker",
            team="API Team",
            experience_years=5,
        ),
        Employee(
            name="Anna Lee",
            position="DevOps Engineer",
            completed_tasks=52,
            performance=4.9,
            skills="AWS, Kubernetes, Terraform, Ansible",
            team="Infrastructure Team",
            experience_years=6,
        ),
        Employee(
            name="John Smith",
            position="Data Scientist",
            completed_tasks=29,
            performance=4.6,
            skills="Python, ML, SQL, Pandas",
            team="AI Team",
            experience_years=3,
        ),
    ]
