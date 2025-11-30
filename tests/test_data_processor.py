from src.processing.processing_data import DataProcessor


def test_read_csv_parses_employee_fields(tmp_path):
    """Проверяет корректность чтения CSV в объекты Employee."""

    csv_file = tmp_path / "employees.csv"
    csv_file.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Alex,Backend,10,4.5,\"Python,SQL\",API,3\n",
        encoding="utf-8"
    )

    employees = DataProcessor.read_csv(str(csv_file))

    assert len(employees) == 1

    emp = employees[0]
    assert emp.name == "Alex"
    assert emp.position == "Backend"
    assert emp.completed_tasks == 10
    assert emp.performance == 4.5
    assert emp.skills == ["Python", "SQL"]
    assert emp.team == "API"
    assert emp.experience_years == 3
