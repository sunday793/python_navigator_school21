"""Unit tests for Nearest Neighbor and 2-Opt TSP solvers."""

from pathlib import Path

import pytest

from src.s21_graph.graph import Graph
from src.s21_graph_algorithms.graph_algorithms import GraphAlgorithms

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def _check_tour(graph: Graph, res) -> None:
    assert len(res.vertices) == graph.size + 1
    assert res.vertices[0] == res.vertices[-1]
    assert set(res.vertices[:-1]) == set(range(1, graph.size + 1))
    total = sum(
        graph.get_weight(res.vertices[i], res.vertices[i + 1])
        for i in range(len(res.vertices) - 1)
    )
    assert res.distance == pytest.approx(total)


def test_nearest_neighbor_and_two_opt_on_sample_graphs():
    for fname in ("graph_1.txt", "graph_2.txt", "graph_3.txt"):
        g = Graph.load_graph_from_file(str(DATA_DIR / fname))
        nn = GraphAlgorithms.solve_traveling_salesman_problem_nearest_neighbor(
            g
        )
        opt = GraphAlgorithms.solve_traveling_salesman_problem_two_opt(g)
        _check_tour(g, nn)
        _check_tour(g, opt)
        assert opt.distance <= nn.distance


def test_two_opt_improves_suboptimal_tour():
    g = Graph(
        [
            [0, 1, 10, 1],
            [1, 0, 1, 10],
            [10, 1, 0, 1],
            [1, 10, 1, 0],
        ]
    )
    opt = GraphAlgorithms.solve_traveling_salesman_problem_two_opt(g)
    _check_tour(g, opt)
    assert opt.distance == 4.0


def test_bonus_tsp_fallback_and_errors():
    # Path graph has no Hamiltonian cycle
    path_g = Graph(
        [
            [0, 1, 0, 0],
            [1, 0, 1, 0],
            [0, 1, 0, 1],
            [0, 0, 1, 0],
        ]
    )
    with pytest.raises(ValueError):
        GraphAlgorithms.solve_traveling_salesman_problem_nearest_neighbor(
            path_g
        )
    with pytest.raises(ValueError):
        GraphAlgorithms.solve_traveling_salesman_problem_two_opt(path_g)

    with pytest.raises(ValueError):
        GraphAlgorithms.solve_traveling_salesman_problem_nearest_neighbor(
            Graph()
        )
    with pytest.raises(ValueError):
        GraphAlgorithms.solve_traveling_salesman_problem_two_opt(Graph())