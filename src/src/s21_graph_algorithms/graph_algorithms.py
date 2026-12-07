"""Implementations of graph algorithms using only the Graph public API."""

import heapq
import math

from src.s21_containers.queue import Queue
from src.s21_containers.stack import Stack
from src.s21_graph_algorithms.tsm.ant_colony import solve_tsp_ant_colony
from src.s21_graph_algorithms.tsm.nearest_neighbor import (
    solve_tsp_nearest_neighbor,
)
from src.s21_graph_algorithms.tsm.two_opt import solve_tsp_two_opt
from src.s21_graph_algorithms.tsm_result import TsmResult


class GraphAlgorithms:
    """Collection of graph traversal, shortest path, MST, and TSP methods."""

    @staticmethod
    def _validate_vertex(graph, vertex: int) -> None:
        if graph.size <= 0:
            raise ValueError("Graph is empty")
        if not isinstance(vertex, int) or not (1 <= vertex <= graph.size):
            raise ValueError(
                f"Vertex {vertex} out of range 1..{graph.size}"
            )

    @staticmethod
    def depth_first_search(graph, start_vertex: int) -> list[int]:
        """Non-recursive depth-first search from start_vertex (1-based)."""
        GraphAlgorithms._validate_vertex(graph, start_vertex)
        n = graph.size
        visited = [False] * (n + 1)
        order: list[int] = []
        stack: Stack[int] = Stack.stack()
        stack.push(start_vertex)

        while not stack.is_empty():
            current = stack.pop()
            if visited[current]:
                continue
            visited[current] = True
            order.append(current)
            for neighbor in range(n, 0, -1):
                if not visited[neighbor] and graph.has_edge(
                    current, neighbor
                ):
                    stack.push(neighbor)

        return order

    @staticmethod
    def breadth_first_search(graph, start_vertex: int) -> list[int]:
        """Breadth-first search from start_vertex (1-based)."""
        GraphAlgorithms._validate_vertex(graph, start_vertex)
        n = graph.size
        visited = [False] * (n + 1)
        order: list[int] = []
        queue: Queue[int] = Queue.queue()

        visited[start_vertex] = True
        queue.push(start_vertex)

        while not queue.is_empty():
            current = queue.pop()
            order.append(current)
            for neighbor in range(1, n + 1):
                if not visited[neighbor] and graph.has_edge(
                    current, neighbor
                ):
                    visited[neighbor] = True
                    queue.push(neighbor)

        return order

    @staticmethod
    def get_shortest_path_between_vertices(
        graph, vertex1: int, vertex2: int
    ) -> int | float:
        """Find shortest path weight using Dijkstra's algorithm."""
        GraphAlgorithms._validate_vertex(graph, vertex1)
        GraphAlgorithms._validate_vertex(graph, vertex2)
        if vertex1 == vertex2:
            return 0

        n = graph.size
        dist: list[float] = [math.inf] * (n + 1)
        dist[vertex1] = 0
        heap: list[tuple[float, int]] = [(0, vertex1)]

        while heap:
            curr_dist, u = heapq.heappop(heap)
            if curr_dist > dist[u]:
                continue
            if u == vertex2:
                return int(curr_dist)
            for v in range(1, n + 1):
                weight = graph.get_weight(u, v)
                if weight > 0:
                    new_dist = curr_dist + weight
                    if new_dist < dist[v]:
                        dist[v] = new_dist
                        heapq.heappush(heap, (new_dist, v))

        return math.inf

    @staticmethod
    def get_shortest_paths_between_all_vertices(
        graph,
    ) -> list[list[int | float]]:
        """Find all-pairs shortest paths using Floyd-Warshall."""
        n = graph.size
        if n <= 0:
            raise ValueError("Graph is empty")

        dist: list[list[int | float]] = [
            [math.inf] * n for _ in range(n)
        ]
        for i in range(n):
            for j in range(n):
                if i == j:
                    dist[i][j] = 0
                else:
                    w = graph.get_weight(i + 1, j + 1)
                    if w > 0:
                        dist[i][j] = w

        for k in range(n):
            for i in range(n):
                if dist[i][k] == math.inf:
                    continue
                for j in range(n):
                    candidate = dist[i][k] + dist[k][j]
                    dist[i][j] = min(dist[i][j], candidate)

        return dist

    @staticmethod
    def get_least_spanning_tree(graph) -> list[list[int]]:
        """Find Minimum Spanning Tree adjacency matrix via Prim's algorithm."""
        n = graph.size
        if n <= 0:
            raise ValueError("Graph is empty")

        mst = [[0] * n for _ in range(n)]
        in_mst = [False] * n
        in_mst[0] = True

        for _ in range(n - 1):
            min_w = math.inf
            best_u = -1
            best_v = -1
            for u in range(n):
                if not in_mst[u]:
                    continue
                for v in range(n):
                    if in_mst[v]:
                        continue
                    w = graph.get_weight(u + 1, v + 1)
                    if 0 < w < min_w:
                        min_w = w
                        best_u = u
                        best_v = v

            if best_v == -1:
                raise ValueError(
                    "Cannot build spanning tree: graph is disconnected"
                )
            in_mst[best_v] = True
            mst[best_u][best_v] = int(min_w)
            mst[best_v][best_u] = int(min_w)

        return mst

    @staticmethod
    def solve_traveling_salesman_problem(
        graph, *, seed: int | None = None
    ) -> TsmResult:
        """Solve TSP using the Ant Colony Optimization algorithm."""
        return solve_tsp_ant_colony(graph, seed=seed)

    @staticmethod
    def solve_traveling_salesman_problem_nearest_neighbor(
        graph,
    ) -> TsmResult:
        """Solve TSP using the Nearest Neighbor heuristic (bonus)."""
        return solve_tsp_nearest_neighbor(graph)

    @staticmethod
    def solve_traveling_salesman_problem_two_opt(graph) -> TsmResult:
        """Solve TSP using 2-Opt local search (bonus)."""
        return solve_tsp_two_opt(graph)