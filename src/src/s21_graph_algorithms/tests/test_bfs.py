"""Unit tests for breadth-first search."""

from pathlib import Path

import pytest

from src.s21_graph.graph import Graph
from src.s21_graph_algorithms.graph_algorithms import GraphAlgorithms

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def test_bfs_graph_1():
    g = Graph.load_graph_from_file(str(DATA_DIR / "graph_1.txt"))
    assert GraphAlgorithms.breadth_first_search(g, 1) == [1, 2, 3]


def test_bfs_tree_level_order():
    g = Graph(
        [
            [0, 1, 1, 0, 0],
            [1, 0, 0, 1, 0],
            [1, 0, 0, 0, 1],
            [0, 1, 0, 0, 0],
            [0, 0, 1, 0, 0],
        ]
    )
    assert GraphAlgorithms.breadth_first_search(g, 1) == [1, 2, 3, 4, 5]


def test_bfs_disconnected():
    g = Graph.load_graph_from_file(
        str(DATA_DIR / "graph_disconnected.txt")
    )
    assert GraphAlgorithms.breadth_first_search(g, 1) == [1, 2, 3]
    assert GraphAlgorithms.breadth_first_search(g, 4) == [4, 5]


def test_bfs_invalid_vertex_or_empty():
    empty = Graph()
    with pytest.raises(ValueError):
        GraphAlgorithms.breadth_first_search(empty, 1)

    g = Graph([[0, 1], [1, 0]])
    with pytest.raises(ValueError):
        GraphAlgorithms.breadth_first_search(g, 0)
    with pytest.raises(ValueError):
        GraphAlgorithms.breadth_first_search(g, 3)