class Island:

    def __init__(self, island_id, row, col, required_bridges):

        self.id = island_id
        self.row = row
        self.col = col
        self.required_bridges = required_bridges
        self.current_bridges = 0

    @property
    def clue(self):
        return self.required_bridges
