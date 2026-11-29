"""Domain model for Hashiwokakero (Hashi) puzzles."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Island:
    """An island at (row, col) with a bridge-count clue."""

    row: int
    col: int
    clue: int


class Puzzle:
    """A grid of numbered islands with empty cells in between."""

    def __init__(self, islands, rows: int = 0, cols: int = 0) -> None:
        self.islands = tuple(islands)
        self.rows = rows or (max((i.row for i in self.islands), default=-1) + 1)
        self.cols = cols or (max((i.col for i in self.islands), default=-1) + 1)

    @classmethod
    def from_string(cls, text: str) -> "Puzzle":
        """Parse a puzzle from text: digits are islands, anything else is empty."""
        lines = [line.rstrip("\r\n") for line in text.strip().splitlines()]
        islands = [
            Island(row, col, int(char))
            for row, line in enumerate(lines)
            for col, char in enumerate(line)
            if char.isdigit()
        ]
        return cls(islands, len(lines), max((len(line) for line in lines), default=0))

    def __repr__(self) -> str:
        return (
            f"Puzzle(rows={self.rows}, cols={self.cols}, "
            f"islands={len(self.islands)})"
        )
