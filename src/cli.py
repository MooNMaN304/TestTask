import argparse
from tabulate import tabulate
import sys

from src.processing.processing_data import DataProcessor
from src.processing.form_report import REPORT_REGISTRY


def parse_args():
    parser = argparse.ArgumentParser(
        description="Developer performance report generator")

    parser.add_argument("--files", nargs="+", required=True,
                        help="One or more CSV input files")
    parser.add_argument("--report", required=True,
                        help="Report type (e.g. performance)")

    return parser.parse_args()


def main():
    args = parse_args()

    if args.report not in REPORT_REGISTRY:
        print(f"Unknown report '{args.report}'", file=sys.stderr)
        print(f"Available reports: {', '.join(REPORT_REGISTRY.keys())}",
              file=sys.stderr)
        return 1

    employees = DataProcessor.combine_files(args.files)
    report_func = REPORT_REGISTRY[args.report]
    reports = report_func(employees)

    table = [
        [r.position, r.performance_summary]
        for r in reports
    ]

    print(tabulate(table,
                   headers=["Position", "Avg Performance"], tablefmt="github"))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
