"""Input utilities for the console application."""

from collections.abc import Callable


def read_int(
    prompt: str,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Prompt until a valid integer is entered."""
    while True:
        raw = input_fn(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            output_fn("Invalid input: please enter an integer.")


def read_positive_int(
    prompt: str,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Prompt until a positive integer (> 0) is entered."""
    while True:
        value = read_int(prompt, input_fn=input_fn, output_fn=output_fn)
        if value > 0:
            return value
        output_fn("Value must be a positive integer.")


def read_vertex(
    prompt: str,
    max_vertex: int,
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> int:
    """Prompt until a valid 1-based vertex index is entered."""
    while True:
        value = read_int(prompt, input_fn=input_fn, output_fn=output_fn)
        if 1 <= value <= max_vertex:
            return value
        output_fn(f"Vertex must be between 1 and {max_vertex}.")