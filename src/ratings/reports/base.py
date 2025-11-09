from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Sequence, Tuple

from ..io import Product


class Report(ABC):
    @classmethod
    def name(cls) -> str:
        return cls.__name__.replace("Report", "").lower().replace("_", "-")

    @abstractmethod
    def build(self, data: List[Product]) -> Tuple[Sequence[str], List[Sequence[str]]]:
        ...
