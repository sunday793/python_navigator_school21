"""Graph representation using an adjacency matrix."""

from pathlib import Path


class _LoadGraphMethod:
    """Descriptor allowing classmethod and instance-method graph loading."""

    def __init__(self, func):
        self._func = func

    def __get__(self, instance, owner=None):
        cls = owner if owner is not None else type(instance)
        return lambda filename: self._func(cls, instance, filename)


class Graph:
    """Graph stored as a dynamically sized adjacency matrix."""

    def __init__(self, adjacency_matrix: list[list[int]] | None = None):
        if adjacency_matrix is None:
            self._size: int = 0
            self._matrix: list[list[int]] = []
            return
        self._validate_matrix(adjacency_matrix)
        self._size = len(adjacency_matrix)
        self._matrix = [row[:] for row in adjacency_matrix]

    @staticmethod
    def _validate_matrix(matrix: list[list[int]]) -> None:
        n = len(matrix)
        if n == 0:
            raise ValueError("Graph must have at least one vertex")
        for row in matrix:
            if len(row) != n:
                raise ValueError("Adjacency matrix must be square")
            for weight in row:
                if not isinstance(weight, int) or weight < 0:
                    raise ValueError(
                        "Edge weights must be non-negative integers"
                    )

    @staticmethod
    def _parse_graph_file(filename: str) -> list[list[int]]:
        path = Path(filename)
        if not path.is_file():
            raise FileNotFoundError(f"Graph file not found: {filename}")

        lines = [
            line.strip()
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        if not lines:
            raise ValueError("Graph file is empty")

        try:
            n = int(lines[0])
        except ValueError as exc:
            raise ValueError("First line must be an integer size") from exc

        if n <= 0:
            raise ValueError("Vertex count must be a positive integer")
        if len(lines) - 1 != n:
            raise ValueError(
                f"Expected {n} matrix rows, got {len(lines) - 1}"
            )

        matrix: list[list[int]] = []
        for idx, line in enumerate(lines[1:], start=1):
            parts = line.split()
            if len(parts) != n:
                raise ValueError(
                    f"Row {idx} must have {n} values, got {len(parts)}"
                )
            try:
                row = [int(token) for token in parts]
            except ValueError as exc:
                raise ValueError(
                    f"Row {idx} contains non-integer values"
                ) from exc
            matrix.append(row)

        Graph._validate_matrix(matrix)
        return matrix

    @_LoadGraphMethod
    def load_graph_from_file(
        cls, instance: "Graph | None", filename: str
    ) -> "Graph":
        """Load a graph from an adjacency matrix file."""
        matrix = cls._parse_graph_file(filename)
        if instance is None:
            return cls(matrix)
        instance._size = len(matrix)
        instance._matrix = matrix
        return instance

    def _is_undirected(self) -> bool:
        for i in range(self._size):
            for j in range(i + 1, self._size):
                if self._matrix[i][j] != self._matrix[j][i]:
                    return False
        return True

    def _is_weighted(self) -> bool:
        for row in self._matrix:
            for weight in row:
                if weight > 1:
                    return True
        return False

    def export_graph_to_dot(self, filename: str) -> None:
        """Export the graph to a Graphviz DOT file."""
        if self._size == 0:
            raise ValueError("Cannot export an empty graph")

        undirected = self._is_undirected()
        weighted = self._is_weighted()
        header = "graph graphname {" if undirected else "digraph graphname {"
        connector = "--" if undirected else "->"

        lines = [header]
        for v in range(1, self._size + 1):
            lines.append(f"    {v};")

        for i in range(self._size):
            start_j = i if undirected else 0
            for j in range(start_j, self._size):
                weight = self._matrix[i][j]
                if weight > 0:
                    label = f" [label={weight}]" if weighted else ""
                    lines.append(
                        f"    {i + 1} {connector} {j + 1}{label};"
                    )
        lines.append("}")

        Path(filename).write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )

    @property
    def size(self) -> int:
        """Return the number of vertices in the graph."""
        return self._size

    def _validate_vertex(self, vertex: int) -> None:
        if not isinstance(vertex, int) or not (1 <= vertex <= self._size):
            raise ValueError(
                f"Vertex {vertex} out of range 1..{self._size}"
            )

    def get_weight(self, u: int, v: int) -> int:
        """Return edge weight between 1-based vertices u and v (0 if none)."""
        self._validate_vertex(u)
        self._validate_vertex(v)
        return self._matrix[u - 1][v - 1]

    def has_edge(self, u: int, v: int) -> bool:
        """Return True if an edge exists from u to v (1-based)."""
        return self.get_weight(u, v) > 0

    @property
    def adjacency_matrix(self) -> list[list[int]]:
        """Return a copy of the adjacency matrix."""
        return [row[:] for row in self._matrix]