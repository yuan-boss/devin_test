"""A small command-line greeting program."""

import argparse
import sys


def greet(name: str = "World", greeting: str = "Hello") -> str:
    """Return a greeting message for the given name."""
    return f"{greeting}, {name}!"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Print a friendly greeting.")
    parser.add_argument(
        "name",
        nargs="?",
        default="World",
        help="Name to greet (default: World).",
    )
    parser.add_argument(
        "-g",
        "--greeting",
        default="Hello",
        help="Greeting word to use (default: Hello).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    print(greet(args.name, args.greeting))


if __name__ == "__main__":
    main(sys.argv[1:])
