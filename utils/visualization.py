"""ASCII rendering for puzzles and solutions."""

from __future__ import annotations

from puzzle.puzzle import Puzzle


def render_ascii(puzzle: Puzzle) -> str:
    """Render the puzzle grid as plain text (islands shown by their clues)."""
    grid = [["." for _ in range(puzzle.cols)] for _ in range(puzzle.rows)]
    for island in puzzle.islands:
        if 0 <= island.row < puzzle.rows and 0 <= island.col < puzzle.cols:
            grid[island.row][island.col] = str(island.clue)
    return "\n".join(" ".join(row) for row in grid)
