import random
from engine.bitboard import TOTAL_BITS, pos, ROWS, COLS


# Zobrist tables (49 entries)
ZOBRIST_P1 = [random.getrandbits(64) for _ in range(TOTAL_BITS)]
ZOBRIST_P2 = [random.getrandbits(64) for _ in range(TOTAL_BITS)]


def compute_hash(board):
    h = 0

    for c in range(COLS):
        for r in range(ROWS):
            bit_i = pos(r, c)
            mask = 1 << bit_i

            if board.p1 & mask:
                h ^= ZOBRIST_P1[bit_i]
            elif board.p2 & mask:
                h ^= ZOBRIST_P2[bit_i]

    return h
