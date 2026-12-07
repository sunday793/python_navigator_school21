"""Unit tests for Ant Colony Optimization TSP solver."""

from pathlib import Path

import pytest

from src.s21_graph.graph import Graph
from src.s21_graph_algorithms.graph_algorithms import GraphAlgorithms
from src.s21_graph_algorithms.tsm_result import TsmResult

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def _assert_valid_tour(graph: Graph, res: TsmResult) -> None:
    assert isinstance(res, TsmResult)
    assert len(res.vertices) == graph.size + 1
    assert res.vertices[0] == res.vertices[-1]
    assert set(res.vertices[:-1]) == set(range(1, graph.size + 1))

    dist = 0.0
    for idx in range(len(res.vertices) - 1):
        w = graph.get_weight(res.vertices[idx], res.vertices[idx + 1])
        assert w > 0
        dist += w
    assert res.distance == pytest.approx(dist)


def test_tsm_graph_1_and_2():
    g1 = Graph.load_graph_from_file(str(DATA_DIR / "graph_1.txt"))
    res1 = GraphAlgorithms.solve_traveling_salesman_problem(g1, seed=42)
    _assert_valid_tour(g1, res1)
    assert res1.distance == 6.0

    g2 = Graph.load_graph_from_file(str(DATA_DIR / "graph_2.txt"))
    res2 = GraphAlgorithms.solve_traveling_salesman_problem(g2, seed=42)
    _assert_valid_tour(g2, res2)
    assert res2.distance == 22.0


def test_tsm_eleven_vertices_example():
    matrix = [
        [0, 29, 20, 21, 16, 31, 100, 12, 4, 31, 18],
        [29, 0, 15, 29, 28, 40, 72, 21, 29, 41, 12],
        [20, 15, 0, 15, 14, 25, 81, 9, 23, 27, 13],
        [21, 29, 15, 0, 4, 12, 92, 12, 25, 13, 25],
        [16, 28, 14, 4, 0, 16, 94, 9, 20, 16, 22],
        [31, 40, 25, 12, 16, 0, 95, 24, 36, 3, 37],
        [100, 72, 81, 92, 94, 95, 0, 90, 101, 99, 84],
        [12, 21, 9, 12, 9, 24, 90, 0, 15, 25, 13],
        [4, 29, 23, 25, 20, 36, 101, 15, 0, 35, 18],
        [31, 41, 27, 13, 16, 3, 99, 25, 35, 0, 38],
        [18, 12, 13, 25, 22, 37, 84, 13, 18, 38, 0],
    ]
    g = Graph(matrix)
    res = GraphAlgorithms.solve_traveling_salesman_problem(g, seed=42)
    _assert_valid_tour(g, res)
    assert res.distance == 253.0


def test_tsm_single_vertex_and_errors():
    g_loop = Graph([[7]])
    res = GraphAlgorithms.solve_traveling_salesman_problem(g_loop)
    assert res.vertices == [1, 1]
    assert res.distance == 7.0

    with pytest.raises(ValueError):
        GraphAlgorithms.solve_traveling_salesman_problem(Graph())
    with pytest.raises(ValueError):
        GraphAlgorithms.solve_traveling_salesman_problem(Graph([[0]]))

    gd = Graph.load_graph_from_file(
        str(DATA_DIR / "graph_disconnected.txt")
    )
    with pytest.raises(ValueError):
        GraphAlgorithms.solve_traveling_salesman_problem(gd, seed=1)