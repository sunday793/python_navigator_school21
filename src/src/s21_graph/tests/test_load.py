"""Unit tests for loading graphs from files."""

from pathlib import Path

import pytest

from src.s21_graph.graph import Graph

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def test_load_graph_classmethod():
    graph = Graph.load_graph_from_file(str(DATA_DIR / "graph_1.txt"))
    assert graph.size == 3
    assert graph.adjacency_matrix == [
        [0, 1, 2],
        [1, 0, 3],
        [2, 3, 0],
    ]


def test_load_graph_instance_method():
    graph = Graph()
    returned = graph.load_graph_from_file(str(DATA_DIR / "graph_loops.txt"))
    assert returned is graph
    assert graph.size == 4
    assert graph.get_weight(1, 1) == 5


def test_load_missing_file():
    with pytest.raises(FileNotFoundError):
        Graph.load_graph_from_file("non_existent_graph.txt")


@pytest.mark.parametrize(
    "content",
    [
        "",
        "abc\n0\n",
        "0\n",
        "-2\n",
        "2\n0 1\n",
        "2\n0 1 2\n1 0\n",
        "2\n0 x\n1 0\n",
        "2\n0 -1\n1 0\n",
    ],
)
def test_load_invalid_files(tmp_path, content):
    bad_file = tmp_path / "bad.txt"
    bad_file.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError):
        Graph.load_graph_from_file(str(bad_file))