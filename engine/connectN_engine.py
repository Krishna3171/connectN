from engine.bitboard import Bitboard
from engine.search import SearchEngine

class ConnectNEngine:
    def __init__(self, N=4):
        self.N = N
        self.board = Bitboard()
        self.search = SearchEngine(N)

    def make_move(self, col):
        return self.board.make_move(col)

    def ai_move(self, depth):
        mv = self.search.find_best_move(self.board, depth)
        self.board.make_move(mv)
        return mv

    def legal_moves(self):
        return self.board.legal_moves()

    def current_player(self):
        return self.board.current_player()
