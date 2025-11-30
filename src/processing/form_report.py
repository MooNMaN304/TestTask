from collections import defaultdict
from src.models.models_employee import Employee
from src.models.models_report import Report


class ReportBuilder:

    @staticmethod
    def performance_report(employees: list[Employee]) -> list[Report]:
        """Генерирует список Report: по позиции → средняя производительность."""
        totals: dict[str, float] = defaultdict(float)
        counts: dict[str, int] = defaultdict(int)

        for emp in employees:
            totals[emp.position] += emp.performance
            counts[emp.position] += 1

        reports = []
        for pos, total in totals.items():
            avg = round(total / counts[pos], 3)
            reports.append(Report(
                title="performance",
                position=pos,
                performance_summary=avg
            ))

        # сортировка по убыванию эффективности
        reports.sort(key=lambda r: r.performance_summary, reverse=True)

        return reports


# Регистрация отчётов (расширяемость)
REPORT_REGISTRY = {
    "performance": ReportBuilder.performance_report
}
