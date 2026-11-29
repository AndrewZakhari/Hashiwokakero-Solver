"""Tests for puzzle parsing."""

from puzzle.puzzle import Puzzle


def test_from_string_finds_islands() -> None:
    puzzle = Puzzle.from_string("2...2\n.....\n2...2")

    assert (puzzle.rows, puzzle.cols) == (3, 5)
    assert len(puzzle.islands) == 4
    assert puzzle.islands[0].clue == 2


def test_from_string_ignores_empty_cells() -> None:
    puzzle = Puzzle.from_string(".....\n..3..\n.....")

    assert len(puzzle.islands) == 1
    assert (puzzle.islands[0].row, puzzle.islands[0].col) == (1, 2)
