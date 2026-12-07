"""Unit tests for Floyd-Warshall all-pairs shortest paths."""

import math
from pathlib import Path

import pytest

from src.s21_graph.graph import Graph
from src.s21_graph_algorithms.graph_algorithms import GraphAlgorithms

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def test_floyd_warshall_graph_1():
    g = Graph.load_graph_from_file(str(DATA_DIR / "graph_1.txt"))
    assert GraphAlgorithms.get_shortest_paths_between_all_vertices(g) == [
        [0, 1, 2],
        [1, 0, 3],
        [2, 3, 0],
    ]


def test_floyd_warshall_matches_dijkstra():
    g = Graph.load_graph_from_file(str(DATA_DIR / "graph_2.txt"))
    matrix = GraphAlgorithms.get_shortest_paths_between_all_vertices(g)
    for i in range(1, g.size + 1):
        for j in range(1, g.size + 1):
            dijk = GraphAlgorithms.get_shortest_path_between_vertices(
                g, i, j
            )
            assert matrix[i - 1][j - 1] == dijk


def test_floyd_warshall_disconnected():
    g = Graph.load_graph_from_file(
        str(DATA_DIR / "graph_disconnected.txt")
    )
    matrix = GraphAlgorithms.get_shortest_paths_between_all_vertices(g)
    assert matrix[0][3] == math.inf
    assert matrix[3][4] == 3


def test_floyd_warshall_empty_graph():
    with pytest.raises(ValueError):
        GraphAlgorithms.get_shortest_paths_between_all_vertices(Graph())