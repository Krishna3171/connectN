class TranspositionTable:
    def __init__(self):
        self.table = {}

    def lookup(self, key, depth):
        entry = self.table.get(key)
        if entry and entry["depth"] >= depth:
            return entry
        return None

    def store(self, key, depth, score, move):
        self.table[key] = {
            "depth": depth,
            "score": score,
            "move": move
        }
