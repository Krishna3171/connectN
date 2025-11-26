ROWS = 6
COLS = 7
BITS_PER_COL = 7        # industry-standard bitboard representation
TOTAL_BITS = COLS * BITS_PER_COL   # 49 bits


def pos(r, c):
    return c * BITS_PER_COL + r    # SAFE MAPPING (0–48)


class Bitboard:
    def __init__(self):
        self.p1 = 0  # Player 1 bitboard
        self.p2 = 0  # Player 2 bitboard
        self.heights = [0] * COLS    # next free row in each column
        self.total_moves = 0

    def clone(self):
        b = Bitboard()
        b.p1 = self.p1
        b.p2 = self.p2
        b.heights = self.heights[:]
        b.total_moves = self.total_moves
        return b

    def current_player(self):
        # Player 1 moves on even turns
        return 1 if self.total_moves % 2 == 0 else 2

    def make_move(self, col):
        if col < 0 or col >= COLS:
            return False

        if self.heights[col] >= ROWS:
            return False  # column full

        row = self.heights[col]

        bit = 1 << pos(row, col)

        self.total_moves += 1
        self.heights[col] += 1

        if self.current_player() == 2:
            self.p1 |= bit
        else:
            self.p2 |= bit

        return True

    def legal_moves(self):
        return [c for c in range(COLS) if self.heights[c] < ROWS]

    def get_bitboard(self, player):
        return self.p1 if player == 1 else self.p2
