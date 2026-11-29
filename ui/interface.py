"""Small command-line helpers for choosing and displaying results."""

from __future__ import annotations

ALGORITHMS = ("backtracking", "genetic", "memetic")


def choose_algorithm() -> str:
    """Prompt the user to pick one of the available solvers."""
    print("Available solvers:")
    for index, name in enumerate(ALGORITHMS, start=1):
        print(f"  {index}. {name}")

    while True:
        choice = input(f"Choose [1-{len(ALGORITHMS)}]: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(ALGORITHMS):
            return ALGORITHMS[int(choice) - 1]
        print("Invalid choice, try again.")
