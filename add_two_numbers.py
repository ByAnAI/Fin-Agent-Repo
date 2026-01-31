"""
Add two numbers.

Usage:
  - Interactive:
      python add_two_numbers.py
  - With command-line args:
      python add_two_numbers.py 3 4
"""

from __future__ import annotations

import sys


def add(a: float, b: float) -> float:
    return a + b


def _parse_number(s: str) -> float:
    try:
        return float(s)
    except ValueError as exc:
        raise SystemExit(f"Invalid number: {s!r}") from exc


def main(argv: list[str]) -> int:
    if len(argv) == 3:
        a = _parse_number(argv[1])
        b = _parse_number(argv[2])
    else:
        a = _parse_number(input("Enter first number: ").strip())
        b = _parse_number(input("Enter second number: ").strip())

    print(add(a, b))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
