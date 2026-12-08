#!/usr/bin/env python3
"""A tiny greeting CLI used as the initial commit for magiclois/My."""

import argparse


def greet(name: str = "world") -> str:
    """Return a greeting for the given name."""
    cleaned = name.strip() or "world"
    return f"Hello, {cleaned}!"


def greet_many(name: str = "world", count: int = 1) -> list:
    """Return `count` greetings for the given name.

    Raises ValueError when count is not a positive integer.
    """
    if count < 1:
        raise ValueError("count must be >= 1")
    return [greet(name) for _ in range(count)]


def main() -> int:
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", nargs="?", default="world", help="who to greet")
    parser.add_argument("--shout", action="store_true", help="upper-case the output")
    parser.add_argument("--count", type=int, default=1, help="how many times to greet")
    args = parser.parse_args()

    try:
        messages = greet_many(args.name, args.count)
    except ValueError as exc:
        parser.error(str(exc))

    for message in messages:
        print(message.upper() if args.shout else message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
