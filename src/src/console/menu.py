"""Interactive menu controller for SimpleNavigator."""

import time
from collections.abc import Callable

from src.console.formatters import (
    format_benchmark,
    format_matrix,
    format_traversal,
    format_tsm_result,
)
from src.console.io_utils import read_positive_int, read_vertex
from src.s21_graph.graph import Graph
from src.s21_graph_algorithms.graph_algorithms import GraphAlgorithms

MENU_TEXT = """
=== SimpleNavigator ===
1. Load graph from file
2. Breadth-first search (BFS)
3. Depth-first search (DFS)
4. Shortest path between two vertices (Dijkstra)
5. Shortest paths between all pairs (Floyd-Warshall)
6. Minimum spanning tree (Prim)
7. Traveling salesman problem (Ant Colony)
8. Compare TSP algorithms speed (bonus)
0. Exit
""".strip()


class ConsoleApp:
    """Console application tying together Graph and GraphAlgorithms."""

    def __init__(
        self,
        input_fn: Callable[[str], str] = input,
        output_fn: Callable[[str], None] = print,
    ) -> None:
        self._input = input_fn
        self._output = output_fn
        self._graph: Graph | None = None

    def _require_graph(self) -> Graph | None:
        if self._graph is None or self._graph.size == 0:
            self._output("No graph loaded. Please load a graph first (1).")
            return None
        return self._graph

    def _handle_load(self) -> None:
        filename = self._input("Enter graph file path: ").strip()
        try:
            self._graph = Graph.load_graph_from_file(filename)
            self._output(
                f"Graph loaded successfully ({self._graph.size} vertices)."
            )
        except (OSError, ValueError) as exc:
            self._output(f"Error loading graph: {exc}")

    def _handle_bfs(self) -> None:
        graph = self._require_graph()
        if graph is None:
            return
        start = read_vertex(
            f"Enter start vertex (1..{graph.size}): ",
            graph.size,
            input_fn=self._input,
            output_fn=self._output,
        )
        order = GraphAlgorithms.breadth_first_search(graph, start)
        self._output(f"BFS: {format_traversal(order)}")

    def _handle_dfs(self) -> None:
        graph = self._require_graph()
        if graph is None:
            return
        start = read_vertex(
            f"Enter start vertex (1..{graph.size}): ",
            graph.size,
            input_fn=self._input,
            output_fn=self._output,
        )
        order = GraphAlgorithms.depth_first_search(graph, start)
        self._output(f"DFS: {format_traversal(order)}")

    def _handle_dijkstra(self) -> None:
        graph = self._require_graph()
        if graph is None:
            return
        v1 = read_vertex(
            f"Enter source vertex (1..{graph.size}): ",
            graph.size,
            input_fn=self._input,
            output_fn=self._output,
        )
        v2 = read_vertex(
            f"Enter target vertex (1..{graph.size}): ",
            graph.size,
            input_fn=self._input,
            output_fn=self._output,
        )
        dist = GraphAlgorithms.get_shortest_path_between_vertices(
            graph, v1, v2
        )
        self._output(f"Shortest path ({v1} -> {v2}): {dist}")

    def _handle_floyd_warshall(self) -> None:
        graph = self._require_graph()
        if graph is None:
            return
        matrix = GraphAlgorithms.get_shortest_paths_between_all_vertices(
            graph
        )
        self._output("All-pairs shortest paths:")
        self._output(format_matrix(matrix))

    def _handle_prim(self) -> None:
        graph = self._require_graph()
        if graph is None:
            return
        try:
            mst = GraphAlgorithms.get_least_spanning_tree(graph)
            self._output("Minimum spanning tree adjacency matrix:")
            self._output(format_matrix(mst))
        except ValueError as exc:
            self._output(f"Error: {exc}")

    def _handle_tsp(self) -> None:
        graph = self._require_graph()
        if graph is None:
            return
        try:
            res = GraphAlgorithms.solve_traveling_salesman_problem(graph)
            self._output(format_tsm_result(res))
        except ValueError as exc:
            self._output(f"Error: {exc}")

    def _handle_tsp_benchmark(self) -> None:
        graph = self._require_graph()
        if graph is None:
            return
        runs = read_positive_int(
            "Enter number of runs N: ",
            input_fn=self._input,
            output_fn=self._output,
        )
        methods = [
            (
                "Ant Colony",
                GraphAlgorithms.solve_traveling_salesman_problem,
            ),
            (
                "Nearest Neighbor",
                GraphAlgorithms.solve_traveling_salesman_problem_nearest_neighbor,
            ),
            (
                "2-Opt",
                GraphAlgorithms.solve_traveling_salesman_problem_two_opt,
            ),
        ]
        results: list[tuple[str, float, float]] = []
        try:
            for name, solver in methods:
                t0 = time.perf_counter()
                last_res = None
                for _ in range(runs):
                    last_res = solver(graph)
                elapsed = time.perf_counter() - t0
                assert last_res is not None
                results.append((name, elapsed, last_res.distance))
            self._output(format_benchmark(results))
        except ValueError as exc:
            self._output(f"Error during benchmark: {exc}")

    def run(self) -> None:
        """Run the main interactive console loop."""
        handlers: dict[str, Callable[[], None]] = {
            "1": self._handle_load,
            "2": self._handle_bfs,
            "3": self._handle_dfs,
            "4": self._handle_dijkstra,
            "5": self._handle_floyd_warshall,
            "6": self._handle_prim,
            "7": self._handle_tsp,
            "8": self._handle_tsp_benchmark,
        }
        while True:
            self._output(MENU_TEXT)
            try:
                choice = self._input("Select option: ").strip()
            except EOFError:
                break
            if choice == "0":
                self._output("Goodbye!")
                break
            handler = handlers.get(choice)
            if handler is None:
                self._output("Unknown option. Please choose 0-8.")
            else:
                handler()