"""Exact backtracking solver for Hashiwokakero puzzles."""

from __future__ import annotations

from puzzle.puzzle import Puzzle


def solve(puzzle: Puzzle) -> dict | None:
    """Return a mapping of island pairs to bridge counts, or None if unsolvable.

    TODO: implement constraint propagation + search, rejecting crossing bridges
    and checking that all islands are connected at the end.
    """
    raise NotImplementedError("Backtracking solver is not implemented yet.")
