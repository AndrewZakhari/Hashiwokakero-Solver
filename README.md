# Hashiwokakero Solver

A Python project for solving **Hashiwokakero** (also known as Hashi / Bridges) puzzles.

Hashi puzzles consist of islands (numbered circles) placed on a grid. The goal is to
connect islands with horizontal or vertical bridges so that:

1. Each island has exactly the number of bridges shown by its clue.
2. Bridges never cross each other.
3. All islands end up in one connected component.
4. At most two bridges connect the same pair of islands.

## Project structure

```
Hashiwokakero-Solver/
├── main.py                     # CLI entry point
├── puzzle/                     # Puzzle representation and parsing
├── algorithms/                 # Backtracking, genetic and memetic solvers
├── graph/                      # Graph helpers and bridge candidates
├── ui/                         # Command-line interface helpers
├── utils/                      # ASCII visualization helpers
├── tests/                      # Pytest test suite
├── requirements.txt
└── .gitignore
```

## Getting started

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
pytest
```

## Puzzle format

Each digit represents an island with that clue; `.` (or any other character)
represents an empty cell. For example:

```
2...2
.....
2...2
```

TODO: add `solve()` implementations for the three algorithms.
