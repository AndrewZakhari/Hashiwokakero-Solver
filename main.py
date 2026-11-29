"""Command-line entry point for the Hashiwokakero solver."""

from __future__ import annotations

import argparse
from pathlib import Path

from puzzle.puzzle import Puzzle
from ui.interface import choose_algorithm
from utils.visualization import render_ascii


def main() -> None:
    parser = argparse.ArgumentParser(description="Solve a Hashiwokakero puzzle.")
    parser.add_argument("puzzle_file", type=Path, help="Path to a text puzzle file")
    parser.add_argument(
        "--algorithm",
        choices=["backtracking", "genetic", "memetic"],
        help="Solver to use (prompts if omitted)",
    )
    args = parser.parse_args()

    puzzle = Puzzle.from_string(args.puzzle_file.read_text(encoding="utf-8"))
    algorithm = args.algorithm or choose_algorithm()

    print(f"Loaded {puzzle} — selected solver: {algorithm}")
    print(render_ascii(puzzle))
    print("TODO: plug in the selected solver and print the solution.")


if __name__ == "__main__":
    main()
