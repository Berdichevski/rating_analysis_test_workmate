from __future__ import annotations

from collections import defaultdict
from typing import List, Sequence, Tuple

from ..io import Product
from .base import Report


class AverageRatingReport(Report):
    @classmethod
    def name(cls) -> str:
        return "average-rating"

    def build(self, data: List[Product]) -> Tuple[Sequence[str], List[Sequence[str]]]:
        sums: dict[str, float] = defaultdict(float)
        counts: dict[str, int] = defaultdict(int)
        canonical: dict[str, str] = {}

        for p in data:
            key = p.brand.strip().lower()
            if not key:
                continue
            canonical.setdefault(key, p.brand.strip())
            sums[key] += p.rating
            counts[key] += 1

        if not counts:
            raise ValueError("no valid brand rows found")

        rows = []
        for key, total in sums.items():
            avg = total / counts[key]
            rows.append((canonical[key], round(avg + 1e-12, 2)))

        rows.sort(key=lambda r: (-r[1], r[0].lower()))
        formatted = [(brand, f"{rating:.2f}") for brand, rating in rows]
        headers = ("brand", "rating")
        return headers, formatted
