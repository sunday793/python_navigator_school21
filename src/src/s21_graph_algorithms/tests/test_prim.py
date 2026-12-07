"""Unit tests for Prim's minimum spanning tree algorithm."""

from pathlib import Path

import pytest

from src.s21_graph.graph import Graph
from src.s21_graph_algorithms.graph_algorithms import GraphAlgorithms

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def _mst_total_weight(matrix: list[list[int]]) -> int:
    total = 0
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            total += matrix[i][j]
    return total


def _mst_edge_count(matrix: list[list[int]]) -> int:
    count = 0
    n = len(matrix)
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] > 0:
                count += 1
    return count


def test_prim_graph_1():
    g = Graph.load_graph_from_file(str(DATA_DIR / "graph_1.txt"))
    mst = GraphAlgorithms.get_least_spanning_tree(g)
    assert mst == [[0, 1, 2], [1, 0, 0], [2, 0, 0]]


def test_prim_graph_2():
    g = Graph.load_graph_from_file(str(DATA_DIR / "graph_2.txt"))
    mst = GraphAlgorithms.get_least_spanning_tree(g)
    assert _mst_edge_count(mst) == g.size - 1
    assert _mst_total_weight(mst) == 10


def test_prim_graph_3_and_loops():
    g3 = Graph.load_graph_from_file(str(DATA_DIR / "graph_3.txt"))
    mst3 = GraphAlgorithms.get_least_spanning_tree(g3)
    assert _mst_edge_count(mst3) == g3.size - 1
    assert _mst_total_weight(mst3) == 31

    gl = Graph.load_graph_from_file(str(DATA_DIR / "graph_loops.txt"))
    mstl = GraphAlgorithms.get_least_spanning_tree(gl)
    for i in range(gl.size):
        assert mstl[i][i] == 0
    assert _mst_total_weight(mstl) == 6


def test_prim_errors():
    with pytest.raises(ValueError):
        GraphAlgorithms.get_least_spanning_tree(Graph())

    gd = Graph.load_graph_from_file(
        str(DATA_DIR / "graph_disconnected.txt")
    )
    with pytest.raises(ValueError):
        GraphAlgorithms.get_least_spanning_tree(gd)