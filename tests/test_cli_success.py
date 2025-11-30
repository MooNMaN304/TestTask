import subprocess
import sys
import pytest


def test_cli_success(tmp_path):
    """Проверяет корректную работу CLI при валидных данных."""

    # создаём временный CSV
    csv_file = tmp_path / "employees.csv"
    csv_file.write_text(
        "name,position,completed_tasks,performance,skills,team,experience_years\n"
        "Alex,Backend,10,4.5,\"Python,SQL\",API,3\n",
        encoding="utf-8",
    )

    # запускаем CLI
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "src.cli",
            "--files",
            str(csv_file),
            "--report",
            "performance"
        ],
        capture_output=True,
        text=True
    )

    assert result.returncode == 0
    assert "Backend" in result.stdout
    assert "4.5" in result.stdout
