from puzzle import Puzzle


def create_example_puzzle():

    puzzle = Puzzle(4, 5)

    puzzle.add_island(0, 0, 0, 2)
    puzzle.add_island(1, 0, 3, 3)
    puzzle.add_island(2, 2, 1, 1)
    puzzle.add_island(3, 3, 4, 2)
    puzzle.add_island(4, 1, 4, 2)

    return puzzle


def display_puzzle(puzzle):

    print("\n--- Puzzle Grid ---")
    puzzle.print_grid()

    print("\n--- Islands ---")
    puzzle.print_islands()

    print("\n--- Possible Connections ---")
    print(puzzle.find_possible_connections())

    print("\n--- Bridges ---")
    puzzle.print_bridges()

    print("\n--- Remaining Bridges ---")

    for island in puzzle.islands:

        remaining = puzzle.get_remaining_bridges(island.id)

        print(f"Island {island.id}: {remaining}")

    print("\n--- Bridge Requirements ---")
    print(puzzle.check_bridge_requirements())


def test_add_and_remove_bridge(puzzle):

    print("\n--- Adding Bridge ---")

    puzzle.add_bridge(0, 1, 1)
    puzzle.print_bridges()

    print("\n--- Removing Bridge ---")

    puzzle.remove_bridge(0, 1, 1)
    puzzle.print_bridges()


def main():

    puzzle = create_example_puzzle()

    display_puzzle(puzzle)

    test_add_and_remove_bridge(puzzle)


if __name__ == "__main__":
    main()