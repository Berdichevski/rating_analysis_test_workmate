from __future__ import annotations

from tabulate import tabulate
from typing import Iterable, Sequence, Any


def print_table(headers: Sequence[str], rows: Iterable[Sequence[Any]]) -> None:
    rows = list(rows)
    print(
        tabulate(
            rows,
            headers=headers,
            tablefmt="grid",
            showindex=range(1, len(rows) + 1),
            disable_numparse=True,
        )
    )
