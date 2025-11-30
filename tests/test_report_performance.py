from src.processing.form_report import ReportBuilder
from src.models.models_employee import Employee


def test_performance_report_calculates_average_and_sorts():
    """Проверяет:
    - корректность среднего значения,
    - корректность сортировки по убыванию.
    """

    employees = [
        Employee(
            name="A",
            position="Backend",
            completed_tasks=10,
            performance=4.0,
            skills=[],
            team="Team1",
            experience_years=3,
        ),
        Employee(
            name="B",
            position="Backend",
            completed_tasks=20,
            performance=5.0,
            skills=[],
            team="Team1",
            experience_years=4,
        ),
        Employee(
            name="C",
            position="Frontend",
            completed_tasks=15,
            performance=3.0,
            skills=[],
            team="Team2",
            experience_years=2,
        ),
    ]

    report = ReportBuilder.performance_report(employees)

    # в отчёте должны быть 2 разных позиции
    assert len(report) == 2

    # Backend → (4.0 + 5.0) / 2
    backend = next(r for r in report if r.position == "Backend")
    assert backend.performance_summary == 4.5

    # сортировка: Backend (4.5) должен быть выше Frontend (3.0)
    assert report[0].position == "Backend"
