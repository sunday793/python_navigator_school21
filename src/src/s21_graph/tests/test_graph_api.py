"""Unit tests for Graph public API."""

import pytest

from src.s21_graph.graph import Graph


def test_empty_graph_init():
    g = Graph()
    assert g.size == 0
    assert g.adjacency_matrix == []


def test_init_and_immutability():
    raw = [[0, 4], [4, 0]]
    g = Graph(raw)
    raw[0][1] = 99
    assert g.get_weight(1, 2) == 4

    matrix_copy = g.adjacency_matrix
    matrix_copy[1][0] = 77
    assert g.get_weight(2, 1) == 4


def test_get_weight_and_has_edge():
    g = Graph([[0, 5, 0], [5, 0, 2], [0, 2, 3]])
    assert g.size == 3
    assert g.has_edge(1, 2) is True
    assert g.has_edge(1, 3) is False
    assert g.has_edge(3, 3) is True
    assert g.get_weight(2, 3) == 2


def test_vertex_out_of_range():
    g = Graph([[0, 1], [1, 0]])
    for bad in (0, 3, -1):
        with pytest.raises(ValueError):
            g.get_weight(bad, 1)
        with pytest.raises(ValueError):
            g.has_edge(1, bad)


def test_invalid_matrix_constructor():
    with pytest.raises(ValueError):
        Graph([])
    with pytest.raises(ValueError):
        Graph([[0, 1], [1]])
    with pytest.raises(ValueError):
        Graph([[0, -1], [-1, 0]])