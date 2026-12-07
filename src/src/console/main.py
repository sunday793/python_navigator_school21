"""Entry point for the SimpleNavigator console application."""

from src.console.menu import ConsoleApp


def main() -> None:
    """Launch the console application."""
    ConsoleApp().run()


if __name__ == "__main__":
    main()