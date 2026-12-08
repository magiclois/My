#!/usr/bin/env python3
"""A tiny greeting CLI used as the initial commit for magiclois/My."""

import argparse


def greet(name: str = "world") -> str:
    """Return a greeting for the given name."""
    cleaned = name.strip() or "world"
    return f"Hello, {cleaned}!"


def main() -> int:
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", nargs="?", default="world", help="who to greet")
    parser.add_argument("--shout", action="store_true", help="upper-case the output")
    args = parser.parse_args()

    message = greet(args.name)
    print(message.upper() if args.shout else message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
