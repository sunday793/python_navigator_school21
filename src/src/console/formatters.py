"""Output formatting helpers for the console application."""

import math

from src.s21_graph_algorithms.tsm_result import TsmResult


def format_traversal(order: list[int]) -> str:
    """Format a BFS/DFS vertex traversal order."""
    return " -> ".join(str(v) for v in order)


def format_matrix(matrix: list[list[int | float]]) -> str:
    """Format a 2D numeric matrix into aligned columns."""
    str_rows = [
        ["INF" if val == math.inf else str(val) for val in row]
        for row in matrix
    ]
    width = max(
        (len(cell) for row in str_rows for cell in row),
        default=1,
    )
    return "\n".join(
        " ".join(cell.rjust(width) for cell in row) for row in str_rows
    )


def format_tsm_result(result: TsmResult) -> str:
    """Format a TsmResult route and distance."""
    route = " -> ".join(str(v) for v in result.vertices)
    dist = (
        int(result.distance)
        if result.distance.is_integer()
        else result.distance
    )
    return f"Route: {route}\nDistance: {dist}"


def format_benchmark(results: list[tuple[str, float, float]]) -> str:
    """Format TSP benchmark results: (name, elapsed_sec, last_distance)."""
    lines = ["Benchmark results:"]
    for name, elapsed, dist in results:
        dist_str = int(dist) if float(dist).is_integer() else f"{dist:.2f}"
        lines.append(
            f"  {name}: {elapsed:.6f} s (last distance: {dist_str})"
        )
    return "\n".join(lines)