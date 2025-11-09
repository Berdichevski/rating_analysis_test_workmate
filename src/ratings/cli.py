from __future__ import annotations

import argparse
import sys
from typing import List

from .io import read_products
from .tabular import print_table
from .reports.registry import get_report_names, make_report


def parse_args(argv: List[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Создает отчет по переданным CSV-файлам"
    )
    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV-файлам с данными",
    )
    parser.add_argument(
        "--report",
        required=True,
        choices=get_report_names(),
        help="Название требуемого отчета",
    )
    return parser.parse_args(argv)


def main(argv: List[str] | None = None) -> int:
    try:
        args = parse_args(argv)
        data = read_products(args.files)
        report = make_report(args.report)
        headers, rows = report.build(data)
        print_table(headers, rows)
        return 0
    except FileNotFoundError as e:
        print(f"Error: file not found: {e}", file=sys.stderr)
        return 2
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1
