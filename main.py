
# =====================================
# 1. Island Class
# =====================================

class Island:

    def __init__(self, island_id, row, col, required_bridges):

        self.id = island_id
        self.row = row
        self.col = col
        self.required_bridges = required_bridges
        self.current_bridges = 0


# =====================================
# 2. Bridge Class
# =====================================

class Bridge:

    def __init__(self, island1, island2, count=1):

        self.island1 = island1
        self.island2 = island2
        self.count = count


# =====================================
# 3. Puzzle Class
# =====================================

class Puzzle:

    def __init__(self, rows, cols):

        if not isinstance(rows, int) or isinstance(rows, bool) or rows <= 0:
            raise ValueError("Rows must be a positive integer.")

        if not isinstance(cols, int) or isinstance(cols, bool) or cols <= 0:
            raise ValueError("Columns must be a positive integer.")

        self.rows = rows
        self.cols = cols

        self.grid = [
            [None for _ in range(cols)]
            for _ in range(rows)
        ]

        self.islands = []
        self.bridges = []


    # =====================================
    # Add Island
    # =====================================

    def add_island(self, island_id, row, col, required_bridges):

        if not isinstance(row, int) or isinstance(row, bool):
            raise ValueError("Row must be an integer.")

        if not isinstance(col, int) or isinstance(col, bool):
            raise ValueError("Column must be an integer.")

        if not isinstance(required_bridges, int) or isinstance(required_bridges, bool):
            raise ValueError("Required bridges must be an integer.")

        if required_bridges < 0:
            raise ValueError("Required bridges cannot be negative.")

        if not (0 <= row < self.rows and 0 <= col < self.cols):
            raise ValueError("Island position is outside the grid.")

        if self.grid[row][col] is not None:
            raise ValueError("This position is already occupied.")

        if self.get_island_by_id(island_id) is not None:
            raise ValueError("Island ID already exists.")

        island = Island(island_id, row, col, required_bridges)

        self.islands.append(island)
        self.grid[row][col] = island

        return island


    # =====================================
    # Get Island By ID
    # =====================================

    def get_island_by_id(self, island_id):

        for island in self.islands:

            if island.id == island_id:
                return island

        return None


    # =====================================
    # Check If There Is An Island Between
    # =====================================

    def is_island_between(self, island1, island2):

        if island1.row == island2.row:

            row = island1.row

            start = min(island1.col, island2.col) + 1
            end = max(island1.col, island2.col)

            for col in range(start, end):

                if self.grid[row][col] is not None:
                    return True

        elif island1.col == island2.col:

            col = island1.col

            start = min(island1.row, island2.row) + 1
            end = max(island1.row, island2.row)

            for row in range(start, end):

                if self.grid[row][col] is not None:
                    return True

        else:
            return True

        return False


    # =====================================
    # Find Possible Connections
    # =====================================

    def find_possible_connections(self):

        connections = []

        for island in self.islands:

            for other in self.islands:

                if island.id == other.id:
                    continue

                if island.row == other.row or island.col == other.col:

                    if not self.is_island_between(island, other):

                        pair = (island.id, other.id)

                        reverse_pair = (other.id, island.id)

                        if pair not in connections and reverse_pair not in connections:
                            connections.append(pair)

        return connections


    # =====================================
    # Get Island Neighbors
    # =====================================

    def get_island_neighbors(self, island_id):

        island = self.get_island_by_id(island_id)

        if island is None:
            return []

        neighbors = []

        for other in self.islands:

            if other.id == island_id:
                continue

            if island.row == other.row or island.col == other.col:

                if not self.is_island_between(island, other):
                    neighbors.append(other)

        return neighbors


    # =====================================
    # Get Bridge Between Two Islands
    # =====================================

    def get_bridge_between(self, island1_id, island2_id):

        for bridge in self.bridges:

            if (
                (bridge.island1.id == island1_id and bridge.island2.id == island2_id)
                or
                (bridge.island1.id == island2_id and bridge.island2.id == island1_id)
            ):

                return bridge

        return None


    # =====================================
    # Add Bridge
    # =====================================

    def add_bridge(self, island1_id, island2_id, count=1):

        island1 = self.get_island_by_id(island1_id)
        island2 = self.get_island_by_id(island2_id)

        if island1 is None or island2 is None:
            raise ValueError("One or both islands do not exist.")

        if island1.id == island2.id:
            raise ValueError("Cannot connect an island to itself.")

        if not isinstance(count, int) or isinstance(count, bool) or count not in (1, 2):
            raise ValueError("Bridge count must be 1 or 2.")

        if island1.row != island2.row and island1.col != island2.col:
            raise ValueError("Bridges must be horizontal or vertical.")

        if self.is_island_between(island1, island2):
            raise ValueError("There is another island between them.")

        existing_bridge = self.get_bridge_between(island1_id, island2_id)

        current_count = existing_bridge.count if existing_bridge else 0

        if current_count + count > 2:
            raise ValueError("Maximum two bridges are allowed between islands.")

        if island1.current_bridges + count > island1.required_bridges:
            raise ValueError("Island 1 exceeds its required bridges.")

        if island2.current_bridges + count > island2.required_bridges:
            raise ValueError("Island 2 exceeds its required bridges.")

        if existing_bridge:

            existing_bridge.count += count

        else:

            bridge = Bridge(island1, island2, count)
            self.bridges.append(bridge)

        island1.current_bridges += count
        island2.current_bridges += count

        return True


    # =====================================
    # Remove Bridge
    # =====================================

    def remove_bridge(self, island1_id, island2_id, count=1):

        if not isinstance(count, int) or isinstance(count, bool) or count not in (1, 2):
            raise ValueError("Bridge count must be 1 or 2.")

        bridge = self.get_bridge_between(island1_id, island2_id)

        if bridge is None:
            raise ValueError("Bridge does not exist.")

        if count > bridge.count:
            raise ValueError("Cannot remove more bridges than currently exist.")

        bridge.count -= count

        bridge.island1.current_bridges -= count
        bridge.island2.current_bridges -= count

        if bridge.count == 0:
            self.bridges.remove(bridge)

        return True


    # =====================================
    # Check Bridge Requirements
    # =====================================

    def check_bridge_requirements(self):

        for island in self.islands:

            if island.current_bridges != island.required_bridges:
                return False

        return True


    # =====================================
    # Get Remaining Bridges
    # =====================================

    def get_remaining_bridges(self, island_id):

        island = self.get_island_by_id(island_id)

        if island is None:
            raise ValueError("Island does not exist.")

        return island.required_bridges - island.current_bridges


    # =====================================
    # Get Island Degree
    # =====================================

    def get_island_degree(self, island_id):

        degree = 0

        for bridge in self.bridges:

            if (
                bridge.island1.id == island_id
                or bridge.island2.id == island_id
            ):

                degree += 1

        return degree


    # =====================================
    # Reset Puzzle
    # =====================================

    def reset_puzzle(self):

        self.bridges.clear()

        for island in self.islands:

            island.current_bridges = 0

        for row in range(self.rows):

            for col in range(self.cols):

                self.grid[row][col] = None

        for island in self.islands:

            self.grid[island.row][island.col] = island


    # =====================================
    # Print Grid
    # =====================================

    def print_grid(self):

        for row in self.grid:

            for cell in row:

                if cell is None:
                    print(".", end=" ")

                else:
                    print(cell.required_bridges, end=" ")

            print()


    # =====================================
    # Print Islands
    # =====================================

    def print_islands(self):

        for island in self.islands:

            print(
                f"Island {island.id}: "
                f"Position=({island.row}, {island.col}), "
                f"Required={island.required_bridges}, "
                f"Current={island.current_bridges}"
            )


    # =====================================
    # Print Bridges
    # =====================================

    def print_bridges(self):

        for bridge in self.bridges:

            print(
                f"Bridge: {bridge.island1.id} - "
                f"{bridge.island2.id}, "
                f"Count={bridge.count}"
            )











