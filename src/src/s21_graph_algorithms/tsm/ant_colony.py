"""Ant Colony Optimization solver for the Traveling Salesman Problem."""

import random

from src.s21_graph_algorithms.tsm_result import TsmResult


def _rotate_cycle(cycle: list[int]) -> list[int]:
    """Rotate a closed cycle [v0, ..., v0] so it starts and ends at 1."""
    core = cycle[:-1]
    if 1 in core:
        idx = core.index(1)
        core = core[idx:] + core[:idx]
    return core + [core[0]]


def _is_symmetric(matrix: list[list[int]], n: int) -> bool:
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True


def _build_ant_tour(
    matrix: list[list[int]],
    pheromones: list[list[float]],
    start: int,
    n: int,
    alpha: float,
    beta: float,
    rng: random.Random,
) -> tuple[list[int], float] | None:
    visited = [False] * n
    visited[start] = True
    path = [start]
    total_dist = 0.0
    curr = start

    for _ in range(n - 1):
        candidates: list[int] = []
        weights: list[float] = []
        for nxt in range(n):
            edge_w = matrix[curr][nxt]
            if not visited[nxt] and edge_w > 0:
                tau = pheromones[curr][nxt] ** alpha
                eta = (1.0 / edge_w) ** beta
                candidates.append(nxt)
                weights.append(tau * eta)

        if not candidates:
            return None

        chosen = rng.choices(candidates, weights=weights, k=1)[0]
        total_dist += matrix[curr][chosen]
        visited[chosen] = True
        path.append(chosen)
        curr = chosen

    return_w = matrix[curr][start]
    if return_w <= 0:
        return None
    total_dist += return_w
    path.append(start)
    return [v + 1 for v in path], total_dist


def solve_tsp_ant_colony(
    graph,
    *,
    num_ants: int | None = None,
    iterations: int = 100,
    alpha: float = 1.0,
    beta: float = 3.0,
    evaporation: float = 0.5,
    q: float = 100.0,
    seed: int | None = None,
) -> TsmResult:
    """Solve TSP using Ant Colony Optimization."""
    n = graph.size
    if n <= 0:
        raise ValueError("Cannot solve TSP on an empty graph")
    if n == 1:
        w = graph.get_weight(1, 1)
        if w <= 0:
            raise ValueError("Cannot solve TSP: no return loop on vertex 1")
        return TsmResult(vertices=[1, 1], distance=float(w))

    matrix = graph.adjacency_matrix
    symmetric = _is_symmetric(matrix, n)
    ants = num_ants if num_ants is not None else max(n * 2, 20)
    rng = random.Random(seed)

    pheromones = [
        [1.0 if (i != j and matrix[i][j] > 0) else 0.0 for j in range(n)]
        for i in range(n)
    ]

    best_tour: list[int] | None = None
    best_dist = float("inf")

    for _ in range(iterations):
        iter_tours: list[tuple[list[int], float]] = []
        for ant_idx in range(ants):
            start = ant_idx % n
            result = _build_ant_tour(
                matrix, pheromones, start, n, alpha, beta, rng
            )
            if result is not None:
                tour, dist = result
                iter_tours.append((tour, dist))
                if dist < best_dist:
                    best_dist = dist
                    best_tour = tour

        for i in range(n):
            for j in range(n):
                if i != j and matrix[i][j] > 0:
                    pheromones[i][j] = max(
                        1e-6, pheromones[i][j] * (1.0 - evaporation)
                    )

        for tour, dist in iter_tours:
            deposit = q / dist
            for idx in range(len(tour) - 1):
                u = tour[idx] - 1
                v = tour[idx + 1] - 1
                pheromones[u][v] += deposit
                if symmetric:
                    pheromones[v][u] += deposit

    if best_tour is None:
        raise ValueError("No valid TSP tour exists for the given graph")

    return TsmResult(vertices=_rotate_cycle(best_tour), distance=best_dist)