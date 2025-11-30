import csv
from src.models.models_employee import Employee


class DataProcessor:

    @staticmethod
    def read_csv(path: str) -> list[Employee]:
        """Читает CSV и возвращает список Employee."""
        employees = []
        with open(path, encoding='utf-8') as file:
            reader = csv.DictReader(file)

            for row in reader:
                employees.append(
                    Employee(
                        name=row["name"],
                        position=row["position"],
                        completed_tasks=int(row["completed_tasks"]),
                        performance=float(row["performance"]),
                        skills=[s.strip() for s in row["skills"].split(",")],
                        team=row["team"],
                        experience_years=int(row["experience_years"]),
                    )
                )

        return employees

    @staticmethod
    def combine_files(paths: list[str]) -> list[Employee]:
        """Читает несколько файлов и возвращает объединённый список Employee."""
        all_employees: list[Employee] = []
        for p in paths:
            all_employees.extend(DataProcessor.read_csv(p))
        return all_employees
