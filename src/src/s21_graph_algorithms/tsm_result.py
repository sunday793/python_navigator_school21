"""Result container for Traveling Salesman Problem algorithms."""

from dataclasses import dataclass


@dataclass
class TsmResult:
    """Stores the route vertices and total route distance."""

    vertices: list[int]
    distance: float