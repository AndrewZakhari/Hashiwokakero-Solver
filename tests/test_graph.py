"""Tests for graph utilities."""

import pytest

from puzzle.puzzle import Puzzle
from graph.graph_utils import Bridge, candidate_bridges, is_connected


def test_candidate_bridges_are_aligned() -> None:
    puzzle = Puzzle.from_string("1.1\n...\n1.1")
    bridges = candidate_bridges(puzzle)

    assert Bridge(0, 1) in bridges
    assert Bridge(0, 2) in bridges
    assert all(
        puzzle.islands[b.a].row == puzzle.islands[b.b].row
        or puzzle.islands[b.a].col == puzzle.islands[b.b].col
        for b in bridges
    )


@pytest.mark.skip(reason="Solver integration pending")
def test_is_connected_with_full_bridge_set() -> None:
    pass
