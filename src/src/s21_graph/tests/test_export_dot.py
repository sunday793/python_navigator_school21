"""Unit tests for DOT export."""

import pytest

from src.s21_graph.graph import Graph


def test_export_undirected_unweighted(tmp_path):
    g = Graph([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
    out = tmp_path / "undirected.dot"
    g.export_graph_to_dot(str(out))
    text = out.read_text(encoding="utf-8")
    assert text.startswith("graph graphname {")
    assert "1 -- 2;" in text
    assert "2 -- 3;" in text
    assert "2 -- 1;" not in text
    assert text.strip().endswith("}")


def test_export_directed_weighted_with_loop(tmp_path):
    g = Graph([[2, 5], [0, 0]])
    out = tmp_path / "directed.dot"
    g.export_graph_to_dot(str(out))
    text = out.read_text(encoding="utf-8")
    assert text.startswith("digraph graphname {")
    assert "1 -> 1 [label=2];" in text
    assert "1 -> 2 [label=5];" in text


def test_export_empty_graph_raises(tmp_path):
    g = Graph()
    with pytest.raises(ValueError):
        g.export_graph_to_dot(str(tmp_path / "empty.dot"))