"""Utilities for turning a puzzle into a graph of possible bridges."""

from __future__ import annotations

from dataclasses import dataclass

from puzzle.puzzle import Puzzle


@dataclass(frozen=True)
class Bridge:
    """A possible bridge between two islands (identities are 0-based indices)."""

    a: int
    b: int


def candidate_bridges(puzzle: Puzzle) -> list[Bridge]:
    """List island pairs aligned horizontally/vertically with no island between."""
    islands = puzzle.islands
    candidates: list[Bridge] = []

    for i, first in enumerate(islands):
        for j in range(i + 1, len(islands)):
            second = islands[j]
            same_row = first.row == second.row
            same_col = first.col == second.col
            if not (same_row or same_col):
                continue

            if same_row:
                lo, hi = sorted((first.col, second.col))
                blocked = any(
                    island.row == first.row and lo < island.col < hi
                    for island in islands
                )
            else:
                lo, hi = sorted((first.row, second.row))
                blocked = any(
                    island.col == first.col and lo < island.row < hi
                    for island in islands
                )

            if not blocked:
                candidates.append(Bridge(i, j))

    return candidates


def is_connected(puzzle: Puzzle, bridges: list[Bridge]) -> bool:
    """Check whether the bridges form a single connected component."""
    if not puzzle.islands:
        return True

    neighbours: dict[int, list[int]] = {i: [] for i in range(len(puzzle.islands))}
    for bridge in bridges:
        neighbours[bridge.a].append(bridge.b)
        neighbours[bridge.b].append(bridge.a)

    seen = {0}
    stack = [0]
    while stack:
        node = stack.pop()
        for neighbour in neighbours[node]:
            if neighbour not in seen:
                seen.add(neighbour)
                stack.append(neighbour)

    return len(seen) == len(puzzle.islands)
