import math
from engine.transposition import TranspositionTable
from engine.evaluator import evaluate_position
from engine.zobrist import compute_hash
from engine.bitboard import ROWS


class SearchEngine:
    def __init__(self, N):
        self.N = N
        self.tt = TranspositionTable()

    def check_win(self, bb):
        # vertical
        if (bb & (bb >> 1) & (bb >> 2) & (bb >> 3)): return True
        # horizontal
        if (bb & (bb >> 7) & (bb >> 14) & (bb >> 21)): return True
        # diag /
        if (bb & (bb >> 6) & (bb >> 12) & (bb >> 18)): return True
        # diag \
        if (bb & (bb >> 8) & (bb >> 16) & (bb >> 24)): return True
        return False

    def alphabeta(self, board, depth, alpha, beta):
        cur = board.current_player()
        opp = 1 if cur == 2 else 2

        if self.check_win(board.get_bitboard(opp)):
            return None, -1e9 - depth

        if depth == 0:
            return None, evaluate_position(board, self.N)

        key = compute_hash(board)
        tt = self.tt.lookup(key, depth)
        if tt:
            return tt["move"], tt["score"]

        legal = board.legal_moves()
        best_move = legal[0]
        best_score = -math.inf

        for mv in legal:
            newb = board.clone()
            newb.make_move(mv)

            _, score = self.alphabeta(newb, depth - 1, -beta, -alpha)
            score = -score

            if score > best_score:
                best_score = score
                best_move = mv

            if best_score > alpha:
                alpha = best_score
            if alpha >= beta:
                break

        self.tt.store(key, depth, best_score, best_move)
        return best_move, best_score

    def find_best_move(self, board, max_depth):
        best = None
        for d in range(1, max_depth + 1):
            best, _ = self.alphabeta(board, d, -math.inf, math.inf)
        return best
