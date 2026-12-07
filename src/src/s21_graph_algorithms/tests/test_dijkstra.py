"""Unit tests for Dijkstra's shortest path algorithm."""

import math
from pathlib import Path

import pytest

from src.s21_graph.graph import Graph
from src.s21_graph_algorithms.graph_algorithms import GraphAlgorithms

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def test_dijkstra_graph_2():
    g = Graph.load_graph_from_file(str(DATA_DIR / "graph_2.txt"))
    assert GraphAlgorithms.get_shortest_path_between_vertices(g, 1, 3) == 8
    assert GraphAlgorithms.get_shortest_path_between_vertices(g, 1, 5) == 7
    assert GraphAlgorithms.get_shortest_path_between_vertices(g, 2, 2) == 0


def test_dijkstra_directed():
    g = Graph([[0, 10, 0], [0, 0, 1], [2, 0, 0]])
    assert GraphAlgorithms.get_shortest_path_between_vertices(g, 1, 3) == 11
    assert GraphAlgorithms.get_shortest_path_between_vertices(g, 3, 2) == 12


def test_dijkstra_unreachable():
    g = Graph.load_graph_from_file(
        str(DATA_DIR / "graph_disconnected.txt")
    )
    res = GraphAlgorithms.get_shortest_path_between_vertices(g, 1, 4)
    assert res == math.inf


def test_dijkstra_invalid_vertices():
    g = Graph([[0, 1], [1, 0]])
    with pytest.raises(ValueError):
        GraphAlgorithms.get_shortest_path_between_vertices(g, 0, 1)
    with pytest.raises(ValueError):
        GraphAlgorithms.get_shortest_path_between_vertices(g, 1, 5)