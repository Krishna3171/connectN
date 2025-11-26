def evaluate_position(board, N):
    score = 0
    center = 3
    score += board.heights[center] * 4
    score += board.total_moves * 0.02
    return score
