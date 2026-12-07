"""Nearest Neighbor heuristic for the Traveling Salesman Problem."""

from src.s21_graph_algorithms.tsm_result import TsmResult


def _rotate_cycle(cycle: list[int]) -> list[int]:
    core = cycle[:-1]
    if 1 in core:
        idx = core.index(1)
        core = core[idx:] + core[:idx]
    return core + [core[0]]


def _greedy_from(
    matrix: list[list[int]], start: int, n: int
) -> tuple[list[int], float] | None:
    visited = [False] * n
    visited[start] = True
    path = [start]
    total_dist = 0.0
    curr = start

    for _ in range(n - 1):
        best_next = -1
        best_w = float("inf")
        for nxt in range(n):
            w = matrix[curr][nxt]
            if not visited[nxt] and 0 < w < best_w:
                best_w = w
                best_next = nxt
        if best_next == -1:
            return None
        visited[best_next] = True
        path.append(best_next)
        total_dist += best_w
        curr = best_next

    return_w = matrix[curr][start]
    if return_w <= 0:
        return None
    total_dist += return_w
    path.append(start)
    return [v + 1 for v in path], total_dist


def _nearest_backtrack(
    matrix: list[list[int]], n: int, max_steps: int = 100_000
) -> tuple[list[int], float] | None:
    """Fallback nearest-first backtracking if greedy hits dead ends."""
    visited = [False] * n
    visited[0] = True
    path = [0]
    steps = 0

    def dfs(curr: int, dist: float) -> tuple[list[int], float] | None:
        nonlocal steps
        steps += 1
        if steps > max_steps:
            return None
        if len(path) == n:
            return_w = matrix[curr][0]
            if return_w > 0:
                return [v + 1 for v in path] + [1], dist + return_w
            return None

        neighbors = [
            (matrix[curr][nxt], nxt)
            for nxt in range(n)
            if not visited[nxt] and matrix[curr][nxt] > 0
        ]
        neighbors.sort()
        for w, nxt in neighbors:
            visited[nxt] = True
            path.append(nxt)
            found = dfs(nxt, dist + w)
            if found is not None:
                return found
            path.pop()
            visited[nxt] = False
        return None

    return dfs(0, 0.0)


def solve_tsp_nearest_neighbor(graph) -> TsmResult:
    """Solve TSP using the Nearest Neighbor greedy heuristic."""
    n = graph.size
    if n <= 0:
        raise ValueError("Cannot solve TSP on an empty graph")
    if n == 1:
        w = graph.get_weight(1, 1)
        if w <= 0:
            raise ValueError("Cannot solve TSP: no return loop on vertex 1")
        return TsmResult(vertices=[1, 1], distance=float(w))

    matrix = graph.adjacency_matrix
    best_tour: list[int] | None = None
    best_dist = float("inf")

    for start in range(n):
        candidate = _greedy_from(matrix, start, n)
        if candidate is not None:
            tour, dist = candidate
            if dist < best_dist:
                best_dist = dist
                best_tour = tour

    if best_tour is None:
        fallback = _nearest_backtrack(matrix, n)
        if fallback is None:
            raise ValueError(
                "Nearest neighbor failed to find a valid TSP tour"
            )
        best_tour, best_dist = fallback

    return TsmResult(vertices=_rotate_cycle(best_tour), distance=best_dist)