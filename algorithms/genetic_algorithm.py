"""Genetic-algorithm solver for Hashiwokakero puzzles."""

from __future__ import annotations

from puzzle.puzzle import Puzzle


def solve(puzzle: Puzzle, population_size: int = 100, generations: int = 500) -> dict | None:
    """Evolve candidate bridge assignments and return the best valid solution.

    TODO: define chromosome, fitness (clue errors, crossings, connectivity),
    selection, crossover and mutation.
    """
    raise NotImplementedError("Genetic algorithm solver is not implemented yet.")
