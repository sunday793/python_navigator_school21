"""Unit tests for the console interface."""

from pathlib import Path

from src.console.menu import ConsoleApp

DATA_DIR = Path(__file__).resolve().parents[3] / "data" / "graphs"


def _run_session(inputs: list[str]) -> str:
    iterator = iter(inputs)
    outputs: list[str] = []

    def fake_input(_prompt: str) -> str:
        return next(iterator)

    def fake_output(msg: str) -> None:
        outputs.append(msg)

    ConsoleApp(input_fn=fake_input, output_fn=fake_output).run()
    return "\n".join(outputs)


def test_console_actions_without_loaded_graph():
    out = _run_session(["2", "9", "0"])
    assert "No graph loaded" in out
    assert "Unknown option" in out
    assert "Goodbye!" in out


def test_console_full_workflow():
    graph_path = str(DATA_DIR / "graph_1.txt")
    out = _run_session(
        [
            "1",
            graph_path,
            "2",
            "1",
            "3",
            "1",
            "4",
            "1",
            "3",
            "5",
            "6",
            "7",
            "8",
            "2",
            "0",
        ]
    )
    assert "Graph loaded successfully (3 vertices)." in out
    assert "BFS: 1 -> 2 -> 3" in out
    assert "DFS: 1 -> 2 -> 3" in out
    assert "Shortest path (1 -> 3): 2" in out
    assert "All-pairs shortest paths:" in out
    assert "Minimum spanning tree adjacency matrix:" in out
    assert "Distance: 6" in out
    assert "Benchmark results:" in out
    assert "Ant Colony:" in out
    assert "Nearest Neighbor:" in out
    assert "2-Opt:" in out


def test_console_invalid_inputs_and_errors():
    disc_path = str(DATA_DIR / "graph_disconnected.txt")
    out = _run_session(
        [
            "1",
            "missing_file.txt",
            "1",
            disc_path,
            "2",
            "abc",
            "99",
            "1",
            "6",
            "7",
            "8",
            "0",
            "1",
            "0",
        ]
    )
    assert "Error loading graph:" in out
    assert "Invalid input: please enter an integer." in out
    assert "Vertex must be between 1 and 5." in out
    assert "Value must be a positive integer." in out
    assert "Error: Cannot build spanning tree" in out
    assert "Error: No valid TSP tour" in out
    assert "Error during benchmark:" in out