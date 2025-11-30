from src.processing.processing_data import DataProcessor


def test_combine_files_merges_multiple_csv(tmp_path):
    """Проверяет объединение нескольких CSV файлов."""

    file1 = tmp_path / "employees1.csv"
    file1.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Alex,Backend,10,4.5,\"Python,SQL\",API,3\n",
        encoding="utf-8",
    )

    file2 = tmp_path / "employees2.csv"
    file2.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Bob,Frontend,12,4.2,\"JS,React\",WEB,2\n",
        encoding="utf-8",
    )

    employees = DataProcessor.combine_files([str(file1), str(file2)])

    assert len(employees) == 2
    assert employees[0].name == "Alex"
    assert employees[1].name == "Bob"
