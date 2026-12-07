"""Unit tests for non-recursive depth-first search."""

from pathlib import Path

import pytest

from src.s21_graph.graph import Graph
from src.s21_graph_algorithms.graph_algorithms import GraphAlgorithms

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def test_dfs_tree_order():
    g = Graph(
        [
            [0, 1, 1, 0, 0],
            [1, 0, 0, 1, 0],
            [1, 0, 0, 0, 1],
            [0, 1, 0, 0, 0],
            [0, 0, 1, 0, 0],
        ]
    )
    assert GraphAlgorithms.depth_first_search(g, 1) == [1, 2, 4, 3, 5]


def test_dfs_with_loops():
    g = Graph.load_graph_from_file(str(DATA_DIR / "graph_loops.txt"))
    order = GraphAlgorithms.depth_first_search(g, 1)
    assert order == [1, 2, 3, 4]


def test_dfs_disconnected():
    g = Graph.load_graph_from_file(
        str(DATA_DIR / "graph_disconnected.txt")
    )
    assert GraphAlgorithms.depth_first_search(g, 1) == [1, 2, 3]
    assert GraphAlgorithms.depth_first_search(g, 5) == [5, 4]


def test_dfs_invalid_vertex_or_empty():
    empty = Graph()
    with pytest.raises(ValueError):
        GraphAlgorithms.depth_first_search(empty, 1)

    g = Graph([[0, 1], [1, 0]])
    with pytest.raises(ValueError):
        GraphAlgorithms.depth_first_search(g, 3)