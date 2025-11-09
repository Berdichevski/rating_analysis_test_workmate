from __future__ import annotations

from typing import List

from .base import Report
from .average_rating import AverageRatingReport

_REGISTRY: dict[str, type[Report]] = {
    AverageRatingReport.name(): AverageRatingReport,
}


def get_report_names() -> List[str]:
    return sorted(_REGISTRY.keys())


def make_report(name: str) -> Report:
    try:
        cls = _REGISTRY[name]
    except KeyError:
        raise ValueError(f"unknown report: {name!r}")
    return cls()
