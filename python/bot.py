"""A noughts and crosses bot. There's a bug in here, on purpose. It's one that really shipped.

A board is nine characters, read like a page: X, O, or _ for an empty square.
"""

EMPTY = "_"
WIN = 100
LOSS = -100
LINES = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
)


def has_won(board: str, player: str) -> bool:
    return any(all(board[square] == player for square in line) for line in LINES)


def empty_squares(board: str) -> list[int]:
    return [square for square, mark in enumerate(board) if mark == EMPTY]


def place(board: str, square: int, player: str) -> str:
    return board[:square] + player + board[square + 1 :]


def next_player(board: str) -> str:
    return "X" if board.count("X") == board.count("O") else "O"


def opponent_of(player: str) -> str:
    return "O" if player == "X" else "X"


def score(board: str, me: str, depth: int) -> int:
    """How good a board is for me, if everyone else is out to get me."""
    if has_won(board, me):
        return WIN - depth
    if has_won(board, opponent_of(me)):
        return LOSS + depth
    squares = empty_squares(board)
    if not squares:
        return LOSS + depth  # A draw. Is it really as bad as losing?
    player = next_player(board)
    scores = [score(place(board, square, player), me, depth + 1) for square in squares]
    return max(scores) if player == me else min(scores)


def best_move(board: str) -> int:
    me = next_player(board)

    def score_after(square: int) -> int:
        return score(place(board, square, me), me, depth=0)

    return max(empty_squares(board), key=score_after)
