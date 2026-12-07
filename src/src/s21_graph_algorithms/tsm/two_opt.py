"""2-Opt local search solver for the Traveling Salesman Problem."""

from src.s21_graph_algorithms.tsm.nearest_neighbor import (
    solve_tsp_nearest_neighbor,
)
from src.s21_graph_algorithms.tsm_result import TsmResult


def _find_any_hamiltonian_cycle(
    matrix: list[list[int]], n: int
) -> list[int] | None:
    """Fallback backtracking search to obtain an initial valid tour."""
    visited = [False] * n
    visited[0] = True
    path = [0]

    def dfs(curr: int) -> bool:
        if len(path) == n:
            return matrix[curr][0] > 0
        neighbors = [
            (matrix[curr][nxt], nxt)
            for nxt in range(n)
            if not visited[nxt] and matrix[curr][nxt] > 0
        ]
        neighbors.sort()
        for _, nxt in neighbors:
            visited[nxt] = True
            path.append(nxt)
            if dfs(nxt):
                return True
            path.pop()
            visited[nxt] = False
        return False

    if dfs(0):
        return [v + 1 for v in path] + [1]
    return None


def _tour_distance(matrix: list[list[int]], tour: list[int]) -> float | None:
    total = 0.0
    for idx in range(len(tour) - 1):
        w = matrix[tour[idx] - 1][tour[idx + 1] - 1]
        if w <= 0:
            return None
        total += w
    return total


def solve_tsp_two_opt(graph) -> TsmResult:
    """Solve TSP using Nearest Neighbor initialization + 2-opt search."""
    n = graph.size
    if n <= 0:
        raise ValueError("Cannot solve TSP on an empty graph")
    if n == 1:
        w = graph.get_weight(1, 1)
        if w <= 0:
            raise ValueError("Cannot solve TSP: no return loop on vertex 1")
        return TsmResult(vertices=[1, 1], distance=float(w))

    matrix = graph.adjacency_matrix
    try:
        initial = solve_tsp_nearest_neighbor(graph)
        tour = initial.vertices[:]
        best_dist = initial.distance
    except ValueError:
        cycle = _find_any_hamiltonian_cycle(matrix, n)
        if cycle is None:
            raise ValueError("No valid TSP tour exists for the given graph")
        tour = cycle
        dist = _tour_distance(matrix, tour)
        if dist is None:
            raise ValueError("No valid TSP tour exists for the given graph")
        best_dist = dist

    improved = True
    while improved:
        improved = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                candidate = (
                    tour[:i]
                    + list(reversed(tour[i : j + 1]))
                    + tour[j + 1 :]
                )
                cand_dist = _tour_distance(matrix, candidate)
                if cand_dist is not None and cand_dist < best_dist:
                    tour = candidate
                    best_dist = cand_dist
                    improved = True
                    break
            if improved:
                break

    return TsmResult(vertices=tour, distance=best_dist)