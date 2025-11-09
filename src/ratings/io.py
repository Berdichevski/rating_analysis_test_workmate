from __future__ import annotations

import csv
from dataclasses import dataclass
from typing import Iterable, List


@dataclass(frozen=True)
class Product:
    name: str
    brand: str
    price: float
    rating: float


def _parse_row(row: dict) -> Product:
    return Product(
        name=row.get("name", "").strip(),
        brand=row.get("brand", "").strip(),
        price=float(row.get("price", "")),
        rating=float(row.get("rating", "")),
    )


def read_products(paths: Iterable[str]) -> List[Product]:
    products: List[Product] = []
    for path in paths:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                products.append(_parse_row(row))
    if not products:
        raise ValueError("no data rows found in provided files")
    return products
