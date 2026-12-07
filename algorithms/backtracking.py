
# =====================================
# Hashiwokakero - Backtracking Solver
# =====================================

def is_connected(puzzle):

    if not puzzle.islands:
        return True

    # DFS using existing bridges only
    visited = set()
    stack = [puzzle.islands[0].id]

    while stack:

        island_id = stack.pop()

        if island_id in visited:
            continue

        visited.add(island_id)

        for bridge in puzzle.bridges:

            if bridge.island1.id == island_id:
                neighbor = bridge.island2.id

            elif bridge.island2.id == island_id:
                neighbor = bridge.island1.id

            else:
                continue

            if neighbor not in visited:
                stack.append(neighbor)

    return len(visited) == len(puzzle.islands)


def bridge_crosses(puzzle, island1, island2):

    # Check if the new bridge crosses an existing bridge
    for bridge in puzzle.bridges:

        a = bridge.island1
        b = bridge.island2

        # Bridges sharing an island are allowed
        if (a.id in (island1.id, island2.id)
                or b.id in (island1.id, island2.id)):
            continue

        # New bridge is horizontal
        if island1.row == island2.row:

            # Existing bridge is vertical
            if a.col == b.col:

                if (min(island1.col, island2.col) < a.col
                        < max(island1.col, island2.col)
                        and min(a.row, b.row) < island1.row
                        < max(a.row, b.row)):
                    return True

        # New bridge is vertical
        else:

            # Existing bridge is horizontal
            if a.row == b.row:

                if (min(island1.row, island2.row) < a.row
                        < max(island1.row, island2.row)
                        and min(a.col, b.col) < island1.col
                        < max(a.col, b.col)):
                    return True

    return False


def backtracking(puzzle):

    connections = puzzle.find_possible_connections()

    # The total required bridges must be even
    total = sum(
        island.required_bridges
        for island in puzzle.islands
    )

    if total % 2 != 0:
        return False

    def solve(index):

        remaining = [
            island.required_bridges - island.current_bridges
            for island in puzzle.islands
        ]

        # an island cannot exceed its requirement
        if any(value < 0 for value in remaining):
            return False

        if sum(remaining) % 2 != 0:
            return False

        # Check whether future connections can satisfy each island
        for island in puzzle.islands:

            possible = 0

            for i in range(index, len(connections)):

                id1, id2 = connections[i]

                if island.id == id1 or island.id == id2:
                    possible += 2

            if puzzle.get_remaining_bridges(island.id) > possible:
                return False

        # All connections have been considered
        if index == len(connections):

            return (
                puzzle.check_bridge_requirements()
                and is_connected(puzzle)
            )

        id1, id2 = connections[index]

        island1 = puzzle.get_island_by_id(id1)
        island2 = puzzle.get_island_by_id(id2)

        max_count = min(
            2,
            puzzle.get_remaining_bridges(id1),
            puzzle.get_remaining_bridges(id2)
        )

        # Try 2, 1, or 0 bridges
        for count in range(max_count, -1, -1):

            if count == 0:

                if solve(index + 1):
                    return True

            else:

                if bridge_crosses(puzzle, island1, island2):
                    continue

                # add_bridge raises ValueError if the bridge is invalid
                try:
                    puzzle.add_bridge(id1, id2, count)

                except ValueError:
                    continue

                if solve(index + 1):
                    return True

                # Undo the choice before trying another one
                puzzle.remove_bridge(id1, id2, count)

        return False

    return solve(0)
